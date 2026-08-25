#!/usr/bin/env python3
"""
generate_manifest.py — 扫描 assets/ 目录，生成 manifest.js（素材清单）

什么时候需要运行它：
  - 你往 assets/Lbody/ 或 assets/Rbody/ 里添加了新的人物图片
  - 你往 assets/mood/ 里添加/替换了背景图
  - 你更换了 assets/logo.png

运行方法（在项目根目录）：
  python3 scripts/generate_manifest.py

命名规则（重要！）：
  左人物：assets/Lbody/Lbody_编号.png      例如 Lbody_43.png
  右人物：assets/Rbody/Rbody_编号.png      例如 Rbody_43.png
  背景：  assets/mood/mood_编号.png        例如 mood_10.png
  编号可以不连续，页面会按编号从小到大排序。

图片微调（可选）：
  如果某个人物放进去后位置偏了，打开 manifest.js，
  在 lbodyOffsets / rbodyOffsets 里找到它的编号，改 [水平, 垂直] 两个数字：
  水平正数向右、负数向左；垂直正数向下、负数向上。单位是像素。
  重新运行本脚本会保留你已经改过的微调数值。
"""

import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ASSETS = os.path.join(ROOT, "assets")
MANIFEST_PATH = os.path.join(ROOT, "manifest.js")

IMG_EXTS = {".png", ".jpg", ".jpeg", ".webp", ".gif"}

# 深色背景的氛围编号：切到这些背景时，logo 和人物自动反白
# 如果你加了新的深色背景，把它的编号加到这个列表里
INVERT_MOODS = [6]

# 背景图缺失时的兜底颜色（一般不用改）
MOOD_FALLBACKS = {
    1: "#ffffff",
    2: "linear-gradient(135deg, #ffeef8 0%, #fff0f5 100%)",
    3: "linear-gradient(135deg, #e8f4ff 0%, #f0f8ff 100%)",
    4: "linear-gradient(135deg, #fffbe8 0%, #fff8dc 100%)",
    5: "linear-gradient(135deg, #e8fff0 0%, #f0fff4 100%)",
    6: "linear-gradient(135deg, #f3e8ff 0%, #f8f0ff 100%)",
    7: "linear-gradient(135deg, #fff0e8 0%, #fff5ee 100%)",
    8: "linear-gradient(135deg, #e8e8e8 0%, #f5f5f5 100%)",
    9: "#1a1a1a",
}


def scan(folder, prefix):
    """返回 {编号: 相对路径}，按编号排序"""
    found = {}
    d = os.path.join(ASSETS, folder)
    if not os.path.isdir(d):
        return found
    for f in os.listdir(d):
        name, ext = os.path.splitext(f)
        if ext.lower() not in IMG_EXTS:
            continue
        m = re.fullmatch(rf"{prefix}_(\d+)", name)
        if m:
            found[int(m.group(1))] = f"assets/{folder}/{f}"
    return dict(sorted(found.items()))


def load_existing_offsets():
    """如果 manifest.js 已存在，保留里面已调好的偏移数值"""
    if not os.path.exists(MANIFEST_PATH):
        return {}, {}
    text = open(MANIFEST_PATH, encoding="utf-8").read()
    m = re.search(r"window\.ASSET_MANIFEST\s*=\s*(\{.*\})\s*;?\s*$", text, re.S)
    if not m:
        return {}, {}
    try:
        data = json.loads(m.group(1))
        return data.get("lbodyOffsets", {}), data.get("rbodyOffsets", {})
    except json.JSONDecodeError:
        print("警告：现有 manifest.js 无法解析，偏移数值将重置为 [0, 0]")
        return {}, {}


def main():
    lbody = scan("Lbody", "Lbody")
    rbody = scan("Rbody", "Rbody")
    moods = scan("mood", "mood")

    if not lbody and not rbody:
        print("错误：assets/Lbody/ 和 assets/Rbody/ 里都没有找到图片。")
        print("请按 Lbody_1.png / Rbody_1.png 的格式命名后再试。")
        sys.exit(1)

    old_l_off, old_r_off = load_existing_offsets()
    # 已存在的图片保留旧偏移；新增图片默认 [0, 0]
    l_off = {str(k): old_l_off.get(str(k), [0, 0]) for k in lbody}
    r_off = {str(k): old_r_off.get(str(k), [0, 0]) for k in rbody}

    logo = None
    for ext in [".png", ".jpg", ".jpeg", ".webp", ".gif"]:
        p = os.path.join(ASSETS, f"logo{ext}")
        if os.path.exists(p):
            logo = f"assets/logo{ext}"
            break

    manifest = {
        "repoUrl": "",  # 仓库地址，留空则自动从 GitHub Pages 网址推断
        "logo": logo,
        "lbody": lbody,
        "rbody": rbody,
        "moods": moods,
        "moodFallbacks": {str(k): v for k, v in MOOD_FALLBACKS.items()},
        "invertMoods": INVERT_MOODS,
        "lbodyOffsets": l_off,
        "rbodyOffsets": r_off,
    }

    js = (
        "// 本文件由 scripts/generate_manifest.py 自动生成，请勿手动增删图片条目。\n"
        "// 要添加素材：把图片放进 assets/ 对应文件夹，然后重新运行该脚本。\n"
        "// 可以手动修改的部分：repoUrl、invertMoods、lbodyOffsets、rbodyOffsets。\n"
        "window.ASSET_MANIFEST = "
        + json.dumps(manifest, ensure_ascii=False, indent=2)
        + ";\n"
    )
    with open(MANIFEST_PATH, "w", encoding="utf-8") as f:
        f.write(js)

    print("manifest.js 已生成：")
    print(f"  左人物 Lbody: {len(lbody)} 个（编号 {min(lbody) if lbody else '-'} ~ {max(lbody) if lbody else '-'}）")
    print(f"  右人物 Rbody: {len(rbody)} 个（编号 {min(rbody) if rbody else '-'} ~ {max(rbody) if rbody else '-'}）")
    print(f"  背景 mood:   {len(moods)} 个")
    print(f"  logo:        {'有' if logo else '无（将显示文字标题）'}")
    print(f"  组合总数:    {max(len(lbody),1) * max(len(rbody),1)} 种")


if __name__ == "__main__":
    main()
