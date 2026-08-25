#!/usr/bin/env python3
"""
build_single_file.py — 把项目打包成「单文件版」HTML

生成 dist/logo-creator-standalone.html：所有图片以 base64 形式内嵌，
双击即可打开使用，不依赖 assets/ 文件夹，导出 PNG 也不受浏览器限制。
适合发给别人直接玩，或者自己在桌面双击使用。

运行方法（在项目根目录）：
  python3 scripts/build_single_file.py
"""

import base64
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MANIFEST_PATH = os.path.join(ROOT, "manifest.js")
INDEX_PATH = os.path.join(ROOT, "index.html")
DIST_DIR = os.path.join(ROOT, "dist")
OUTPUT = os.path.join(DIST_DIR, "logo-creator-standalone.html")

MIME = {".png": "image/png", ".jpg": "image/jpeg", ".jpeg": "image/jpeg",
        ".webp": "image/webp", ".gif": "image/gif"}


def to_data_url(rel_path):
    path = os.path.join(ROOT, rel_path)
    ext = os.path.splitext(path)[1].lower()
    with open(path, "rb") as f:
        return f"data:{MIME.get(ext, 'image/png')};base64," + base64.b64encode(f.read()).decode()


def embed(value):
    """把 manifest 里的相对路径替换成 data URI（递归处理 dict / list / str）"""
    if isinstance(value, str) and value.startswith("assets/"):
        return to_data_url(value)
    if isinstance(value, dict):
        return {k: embed(v) for k, v in value.items()}
    if isinstance(value, list):
        return [embed(v) for v in value]
    return value


def main():
    if not os.path.exists(MANIFEST_PATH):
        print("错误：找不到 manifest.js，请先运行 python3 scripts/generate_manifest.py")
        sys.exit(1)

    text = open(MANIFEST_PATH, encoding="utf-8").read()
    m = re.search(r"window\.ASSET_MANIFEST\s*=\s*(\{.*\})\s*;?\s*$", text, re.S)
    manifest = embed(json.loads(m.group(1)))

    html = open(INDEX_PATH, encoding="utf-8").read()
    inline = "<script>\nwindow.ASSET_MANIFEST = " + json.dumps(manifest, ensure_ascii=False) + ";\n</script>"
    html = html.replace('<script src="manifest.js"></script>', inline)

    os.makedirs(DIST_DIR, exist_ok=True)
    with open(OUTPUT, "w", encoding="utf-8") as f:
        f.write(html)

    size_mb = os.path.getsize(OUTPUT) / (1024 * 1024)
    print("单文件版已生成：")
    print(f"  路径：{OUTPUT}")
    print(f"  大小：{size_mb:.1f} MB")
    print("  双击即可打开，发给朋友也能直接用")


if __name__ == "__main__":
    main()
