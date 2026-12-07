#!/usr/bin/env python3
"""src/app.html にライブラリを埋め込み、1ファイルで動く index.html を作る。

使い方: python3 build.py
"""
from pathlib import Path

root = Path(__file__).resolve().parent
src = (root / "src" / "app.html").read_text(encoding="utf-8")
h2c = (root / "vendor" / "html2canvas.min.js").read_text(encoding="utf-8")
jspdf = (root / "vendor" / "jspdf.umd.min.js").read_text(encoding="utf-8")

for name, code in (("html2canvas", h2c), ("jsPDF", jspdf)):
    if "</script" in code.lower():
        raise SystemExit(f"{name} に </script が含まれているため埋め込めません")

out = src.replace("/*__HTML2CANVAS__*/", h2c).replace("/*__JSPDF__*/", jspdf)
(root / "index.html").write_text(out, encoding="utf-8")
print("index.html を作成しました")
