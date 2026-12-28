#!/usr/bin/env python3
"""Render two user-selected windows at their original playback speed."""

import argparse
import math
import os
from pathlib import Path
import subprocess
import tempfile


FPS = 30


def seconds(value):
    try:
        number = float(value)
    except ValueError as error:
        raise argparse.ArgumentTypeError("enter seconds as a number") from error
    if not math.isfinite(number) or number < 0:
        raise argparse.ArgumentTypeError("enter a finite, nonnegative time")
    return number


def panel(input_index, width, height, label):
    # Use display aspect ratio, including non-square source pixels.
    return (
        f"[{input_index}:v:0]setpts=PTS-STARTPTS,fps={FPS},"
        f"scale=w='max(2,2*floor(min({width},{height}*dar)/2))':"
        f"h='max(2,2*floor(min({height},{width}/dar)/2))',"
        f"setsar=1,pad={width}:{height}:(ow-iw)/2:(oh-ih)/2:color=0x121a22"
        f"[{label}]"
    )


def run(command):
    return subprocess.run(command, check=True, capture_output=True, text=True).stdout


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("before", type=Path)
    parser.add_argument("after", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("--before-start", type=seconds, default=0)
    parser.add_argument("--after-start", type=seconds, default=0)
    parser.add_argument("--duration", type=seconds, required=True)
    parser.add_argument("--stacked", action="store_true", help="stack the clips vertically")
    args = parser.parse_args()

    if args.duration < 1 / FPS:
        parser.error("duration must be at least one frame (1/30 second)")
    if not args.before.is_file() or not args.after.is_file():
        parser.error("before and after must be existing local files")
    if args.output.suffix.lower() != ".mp4":
        parser.error("output must end in .mp4")
    if args.output.exists():
        parser.error("output already exists")

    if args.stacked:
        width, height, stack = 720, 626, "vstack"
    else:
        width, height, stack = 626, 720, "hstack"

    # A fixed gutter separates the two clips without distorting either.
    border = "pad=iw+28:ih:0:0" if not args.stacked else "pad=iw:ih+28:0:0"
    graph = ";".join([
        panel(0, width, height, "before"),
        panel(1, width, height, "after"),
        f"[before]{border}:color=0x11161a[left]",
        f"[left][after]{stack}=inputs=2:shortest=1[out]",
    ])
    try:
        with tempfile.TemporaryDirectory(dir=args.output.parent) as directory:
            staged = Path(directory) / "comparison.mp4"
            run([
                "ffmpeg", "-nostdin", "-v", "error", "-filter_complex_threads", "1",
                "-ss", str(args.before_start), "-i", str(args.before.resolve()),
                "-ss", str(args.after_start), "-i", str(args.after.resolve()),
                "-filter_complex", graph, "-map", "[out]", "-t", str(args.duration),
                "-an", "-c:v", "libx264", "-crf", "18", "-pix_fmt", "yuv420p",
                "-map_metadata", "-1", "-map_chapters", "-1", "-movflags", "+faststart",
                str(staged),
            ])
            rendered_duration = float(run([
                "ffprobe", "-v", "error", "-select_streams", "v:0",
                "-show_entries", "stream=duration", "-of", "csv=p=0", str(staged),
            ]))
            if rendered_duration + 1 / FPS + 0.001 < args.duration:
                parser.exit(1, "one input ended before the requested window completed\n")
            # Same-volume link publishes only a completed file and fails if it already exists.
            os.link(staged, args.output)
    except subprocess.CalledProcessError as error:
        parser.exit(1, f"{error.cmd[0]} failed: {error.stderr.strip()}\n")
    except (OSError, ValueError) as error:
        parser.exit(1, f"{error}\n")

    print(f"Wrote {args.output} ({rendered_duration:.2f}s, video only)")


if __name__ == "__main__":
    main()
