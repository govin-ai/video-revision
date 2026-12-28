# 视频改稿 · Video Revision

把已有视频的反馈翻译成能直接执行的剪辑指令，再用同一镜头对照改前和改后。适合处理动效不明显、画面没跟住主体、字幕挡脸，以及成片和演示剪辑的版本差异。

## 安装

将本仓库克隆到 Codex 的用户技能目录。若另设了 `CODEX_HOME`，使用该目录下的 `skills`。

```sh
git clone https://github.com/govin-ai/video-revision.git "${CODEX_HOME:-$HOME/.codex}/skills/video-revision"
```

需要随项目共享时，把 Skill 目录放进该项目的 `.agents/skills/`。

## 使用

带上成片、时间线或已有反馈，直接调用：

> 用 $video-revision 帮我改这条竖屏。第 4 秒附近玻璃转场不够明显，我想保留现有片尾和音乐。给我一条可发给 Flova Koda 的指令，以及前后对照时该看哪里。

只需起草提示词时可以直接使用。要在剪辑器里执行，需保有对应工程和操作权限。技能可以沿用用户选定的剪辑工具。

[查看三个示例](references/cases.md)

MIT 许可。仓库提供工作流程和文字案例。
