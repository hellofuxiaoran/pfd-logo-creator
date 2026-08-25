# 参与贡献 · Contributing

**中文** | [English](#english)

这个项目最需要的贡献是**更多的人物剪影图**，当然也欢迎代码优化和新功能。

## 方式一：不会写代码（最简单）

1. 打开本仓库的 [Issues](../../issues) 页面，点 **New issue**
2. 标题写「新人物素材：你的名字/昵称」
3. 把你的图片直接拖进正文框上传
4. 提交即可，维护者会帮你加进素材库

## 方式二：自己动手（Fork + Pull Request）

1. 点仓库页面右上角的 **Fork**，把项目复制到你自己的账号下
2. 把你的图片放进对应文件夹，**命名规则很重要**：
   - 左人物：`assets/Lbody/Lbody_编号.png`（接着现有最大编号往后编，例如 `Lbody_43.png`）
   - 右人物：`assets/Rbody/Rbody_编号.png`（例如 `Rbody_43.png`）
   - 新背景：`assets/mood/mood_编号.png`（例如 `mood_10.png`）
3. 在项目根目录运行：
   ```bash
   python3 scripts/generate_manifest.py
   ```
   它会自动把新图片登记进 `manifest.js`。
4. 提交并推送，然后在你 Fork 的页面点 **Contribute → Open pull request**

## 图片规范

- **透明背景 PNG**（必须，否则人物会带底色方块）
- 人物为**纯黑剪影**效果最好（深色背景下会自动反白）
- 竖版构图，宽高比接近 **2:3**（参考尺寸 532×847）
- 人物尽量占满画面、头顶留一点空隙
- 单张建议 < 200KB，太大可以用 [TinyPNG](https://tinypng.com) 压缩

## 位置微调

如果某个人物放进去后位置偏了，不用改代码：
打开 `manifest.js`，在 `lbodyOffsets` 或 `rbodyOffsets` 里找到它的编号，
改 `[水平, 垂直]` 两个数字（正数向右/向下，负数向左/向上，单位 px）。

## 代码贡献

- 所有前端逻辑都在 `index.html` 一个文件里，注释齐全
- 改完代码不需要重新生成 manifest；只有增删图片才需要
- 提 PR 前请简单自测：滑杆、拖拽、Random、导出 PNG、深色背景反白

---

## English

The most wanted contribution is **more figure silhouettes**. Code improvements and new features are welcome too.

### No coding needed

Open a [new Issue](../../issues/new), attach your image, done. A maintainer will add it for you.

### DIY (Fork + Pull Request)

1. Fork this repo.
2. Add your image following the naming convention:
   - Left figures: `assets/Lbody/Lbody_<n>.png` (next available number)
   - Right figures: `assets/Rbody/Rbody_<n>.png`
   - Backgrounds: `assets/mood/mood_<n>.png`
3. Run `python3 scripts/generate_manifest.py` to register the new images.
4. Commit, push, and open a Pull Request.

### Image guidelines

- Transparent-background PNG (required)
- Solid black silhouette works best (auto-inverts on dark moods)
- Portrait orientation, ~2:3 aspect ratio (e.g. 532×847)
- Keep each file under ~200KB (e.g. via TinyPNG)

### Fine-tuning positions

If a figure sits slightly off, edit its entry in `lbodyOffsets` / `rbodyOffsets`
inside `manifest.js`: `[horizontal, vertical]` in px (positive = right/down).
No code changes needed.
