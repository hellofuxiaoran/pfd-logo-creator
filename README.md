# PFD Logo Creator · 双人剪影 Logo 生成器

**中文** | [English](#english)

一个纯前端的小工具：左边一个剪影小人、右边一个剪影小人，随机组合、自由拖拽、切换氛围背景，一键导出 2K PNG 联名 Logo。

用 vibe coding 方式与 Kimi 协作完成，现在开源出来，欢迎大家上传自己画的人物剪影，让组合库越来越大。

![screenshot](docs/screenshot.png)

## 特色

- 🎲 **1764+ 种组合**：42 个左人物 × 42 个右人物，一键 Random
- 🖱️ **自由拖拽**：两个小人都可以用鼠标（或手指）拖到任意位置
- 🎚️ **滑杆精调**：左侧竖滑杆换左人物，底部横滑杆换右人物，实时显示坐标和编号
- 🎨 **氛围背景**：多套背景一键切换，深色背景下人物自动反白
- 📤 **上传你的小人**：页面上的「+ 添加 L / + 添加 R」按钮，直接上传本地图片试玩（仅本次浏览有效）
- 🖼️ **2K PNG 导出**：2560×1440，构图与屏幕所见一致
- 📱 **支持手机**：触屏拖拽、触屏滑杆都可用

## 在线试玩

部署在 GitHub Pages 上（地址见仓库首页 About 区域），手机和电脑浏览器直接打开即可。

## 本地使用

```bash
# 方式一：本地服务器（功能完整，推荐）
cd pfd-logo-creator
python3 -m http.server 8000
# 浏览器打开 http://localhost:8000

# 方式二：生成单文件版，双击打开（方便发给别人）
python3 scripts/build_single_file.py
# 生成 dist/logo-creator-standalone.html
```

> 直接双击 index.html 也能玩，但浏览器安全策略会禁止导出 PNG（页面会给出提示）。

## 项目结构

```
pfd-logo-creator/
├── index.html               # 主页面（全部逻辑都在这里）
├── manifest.js              # 素材清单（脚本自动生成）
├── assets/
│   ├── Lbody/               # 左人物：Lbody_1.png ~ Lbody_42.png
│   ├── Rbody/               # 右人物：Rbody_1.png ~ Rbody_42.png
│   ├── mood/                # 背景：mood_1.png ~ mood_9.png
│   └── logo.png             # 左上角标题 Logo
├── scripts/
│   ├── generate_manifest.py # 加了新图片后运行它
│   └── build_single_file.py # 打包成单文件版
└── docs/                    # README 用到的截图
```

## 参与贡献

- **不会写代码**：开一个 [Issue](../../issues)，把你的剪影图作为附件传上来就行
- **会一点**：Fork → 把图片按命名规则放进 `assets/` → 运行 `python3 scripts/generate_manifest.py` → 提 Pull Request
- 代码优化、新功能点子，同样欢迎 Issue 和 PR

详细说明见 [CONTRIBUTING.md](CONTRIBUTING.md)。

## License

[MIT](LICENSE) — 随意使用、修改、分发，保留版权声明即可。

---

## English

# PFD Logo Creator

A pure front-end tool: two silhouette figures (left & right), random combos, free dragging, switchable mood backgrounds, and one-click 2K PNG export.

Built via vibe coding with Kimi. Now open source — everyone is welcome to upload their own figure silhouettes to grow the combo library.

### Features

- 1764+ combos (42 left × 42 right figures), one-click random
- Drag both figures freely (mouse & touch)
- Pixel-precise sliders with live coordinates
- Mood backgrounds with crossfade; figures auto-invert on dark moods
- Upload your own figures in the browser (session-only)
- 2560×1440 PNG export that matches the on-screen composition

### Run locally

```bash
python3 -m http.server 8000   # then open http://localhost:8000
# or build a double-clickable single file:
python3 scripts/build_single_file.py
```

### Contribute

- No coding? Open an Issue and attach your silhouette PNG.
- Comfortable with Git? Fork → drop images into `assets/` → run `python3 scripts/generate_manifest.py` → open a PR.

See [CONTRIBUTING.md](CONTRIBUTING.md). Licensed under [MIT](LICENSE).
