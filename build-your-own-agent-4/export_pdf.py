#!/usr/bin/env python3
"""把 index.html 导成 1280×720 的 PDF：re-agent架构与复盘.pdf

用法：python3 build.py && python3 export_pdf.py

做法：生成一份打印版 HTML —— 所有 .slide 从「绝对定位 + 只显示当前页」
改成「顺序排列 + 每页一张」，去掉 HUD/进度条/总览层，再交给
Chrome / Chromium headless 的 --print-to-pdf。
"""
import pathlib
import re
import shutil
import subprocess
import sys

ROOT = pathlib.Path(__file__).parent.resolve()
SRC = ROOT / "index.html"
TMP = ROOT / "print.html"
OUT = ROOT / "re-agent架构与复盘.pdf"

MAC_CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
CHROME = (
    shutil.which("google-chrome")
    or shutil.which("chromium")
    or shutil.which("chromium-browser")
    or (MAC_CHROME if pathlib.Path(MAC_CHROME).exists() else None)
)

PRINT_CSS = """
<style id="print-override">
  @page { size: 1280px 720px; margin: 0; }
  html, body { overflow: visible !important; background: #020617 !important; }
  #stage-wrap { position: static !important; display: block !important; }
  #stage { width: 1280px !important; height: auto !important; transform: none !important; }
  .slide {
    position: relative !important;
    inset: auto !important;
    display: flex !important;
    width: 1280px !important;
    height: 720px !important;
    animation: none !important;
    break-after: page;
    page-break-after: always;
    overflow: hidden;
  }
  .slide:last-child { break-after: auto; page-break-after: auto; }
  #hud, #progress, #overview, #toast { display: none !important; }
  .s-foot { right: 60px !important; }
  * { -webkit-print-color-adjust: exact !important; print-color-adjust: exact !important; }
</style>
"""


def main():
    if not SRC.exists():
        sys.exit("先跑 python3 build.py")
    if not CHROME:
        sys.exit("未找到 google-chrome / chromium")

    html = SRC.read_text(encoding="utf-8")
    n = len(re.findall(r'<section class="slide', html))

    # 注入页码后再移除运行态翻页脚本，保证 PDF 页脚同样带 01 / 16 页码
    parts = re.split(r'(<section class="slide\b)', html)
    idx = 0
    rebuilt = [parts[0]]
    for i in range(1, len(parts), 2):
        idx += 1
        pg_txt = f"{idx:02d} / {n:02d}"
        seg = parts[i + 1].replace('<span class="pg"></span>', f'<span class="pg">{pg_txt}</span>', 1)
        rebuilt.append(parts[i] + seg)
    html = "".join(rebuilt)

    # 去掉翻页脚本：它会在加载后给 .slide 加 display:none
    html = re.sub(r"<script>.*?</script>", "", html, flags=re.S)
    html = html.replace("</head>", PRINT_CSS + "</head>")
    TMP.write_text(html, encoding="utf-8")

    OUT.unlink(missing_ok=True)
    subprocess.run(
        [CHROME, "--headless", "--no-sandbox", "--disable-gpu",
         "--no-pdf-header-footer", "--virtual-time-budget=20000",
         f"--print-to-pdf={OUT}", f"file://{TMP}"],
        capture_output=True, check=False)
    TMP.unlink(missing_ok=True)

    if not OUT.exists():
        sys.exit("导出失败：没生成 PDF")
    size = OUT.stat().st_size / 1024 / 1024
    print(f"✓ {OUT.name}  ({n} 页源 · {size:.1f} MB)")


if __name__ == "__main__":
    main()
