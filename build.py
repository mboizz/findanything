"""Menanamkan font ke src/app.html dan menulis index.html. Jalankan: python3 build.py"""
import base64
from pathlib import Path

ROOT = Path(__file__).parent
FONTS = [
    ("IBM Plex Sans", 400, "ibm-plex-sans-latin-400-normal.woff2"),
    ("IBM Plex Sans", 600, "ibm-plex-sans-latin-600-normal.woff2"),
    ("IBM Plex Mono", 400, "ibm-plex-mono-latin-400-normal.woff2"),
]

css = ""
for family, weight, name in FONTS:
    data = base64.b64encode((ROOT / "src/fonts" / name).read_bytes()).decode()
    css += (f'@font-face{{font-family:"{family}";font-weight:{weight};font-display:swap;'
            f'src:url(data:font/woff2;base64,{data}) format("woff2")}}\n')

html = (ROOT / "src/app.html").read_text(encoding="utf-8").replace("/*FONTS*/", css)
(ROOT / "index.html").write_text(html, encoding="utf-8")
print("index.html selesai dibuat")
