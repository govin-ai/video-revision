# 视频改稿 · Video Revision

一个把审片反馈变成剪辑改稿单的 Codex Skill。适合改一处字幕遮挡、调整转场、修正跟踪光效，或核对哪一版成片值得交付。

## 安装和调用

将仓库克隆到 Codex 用户技能目录。随项目共享时，可以放进项目的 `.agents/skills/`。

```sh
git clone https://github.com/govin-ai/video-revision.git "${CODEX_HOME:-$HOME/.codex}/skills/video-revision"
```

带上已有成片、时间线或审片意见，再调用：

> 用 $video-revision 处理这条海岸短片。反馈是「玻璃转场看不出区别」，请只改第 4 秒附近，保留片尾和音乐，先给我改稿指令和验收条件。

## 会交付什么

- **改稿指令**把反馈落到目标版本、镜头、动作及保留条件。支持 Flova Koda，也适用于其他可编辑时间线。
- **对照验收**明确看哪一秒、对齐什么动作，以及哪些变化已经通过原速回看。
- **交付记录**注明实际做到指令、时间线、导出或回看哪一步，方便继续修改或回退。

[改稿案例](references/cases.md)覆盖玻璃折射、提灯跟踪和字幕框选。[对照与验收](references/verification.md)提供交付记录模板，以及一个可选的 FFmpeg 工具。它能做保留画面比例的无声同屏，横屏和竖屏都可用。

[MIT 许可](LICENSE)
