"""Render manuscript.md to a reading PDF (manuscript/manuscript.pdf) with the figures shown above
their legends. Uses the `markdown` package and headless Chrome; the PDF is for reading only.

Usage: uv run --with markdown python manuscript/render_pdf.py
"""
import re
import subprocess
from pathlib import Path

import markdown

HERE = Path(__file__).parent
CHROME = r"C:\Program Files\Google\Chrome\Application\chrome.exe"
CSS = """
@page { size: A4; margin: 22mm 20mm; }
body { font-family: Arial, sans-serif; font-size: 10.5pt; line-height: 1.5; color: #191919; }
h1 { font-size: 17pt; line-height: 1.25; }
h2 { font-size: 13pt; margin-top: 1.6em; border-bottom: 0.5px solid #bbb; }
h3 { font-size: 11pt; margin-top: 1.3em; }
p { margin: 0.5em 0; text-align: justify; }
sup { font-size: 7pt; }
table { border-collapse: collapse; font-size: 8.5pt; margin: 0.6em 0; }
th, td { border-bottom: 0.5px solid #bbb; padding: 2px 6px; text-align: right; }
th:first-child, td:first-child { text-align: left; }
img { width: 100%; margin-top: 1em; break-inside: avoid; }
.fig { break-inside: avoid; }
"""


def main():
    text = (HERE / "manuscript.md").read_text(encoding="utf-8")
    # put each figure above its legend
    text = re.sub(r"^\*\*Figure (\d)\. ",
                  lambda m: f'<img src="../figures/paper/figure{m.group(1)}.png">\n\n'
                            f"**Figure {m.group(1)}. ", text, flags=re.M)
    # references as numbered paragraphs, so that wrapped lines starting with a number are not lists
    i, j = text.index("## References"), text.index("\n## ", text.index("## References") + 1)
    refs = re.sub(r"\n(\d+)\. ", r"\n\n\1\\. ", text[i:j])
    text = text[:i] + refs + text[j:]
    body = markdown.markdown(text, extensions=["tables"])
    html = HERE / "manuscript.html"
    html.write_text(f'<!DOCTYPE html><html><head><meta charset="utf-8"><style>{CSS}</style>'
                    f"</head><body>{body}</body></html>", encoding="utf-8")
    pdf = HERE / "manuscript.pdf"
    subprocess.run([CHROME, "--headless", "--disable-gpu", "--no-pdf-header-footer",
                    f"--print-to-pdf={pdf}", html.as_uri()], check=True, capture_output=True)
    html.unlink()
    print(pdf)


if __name__ == "__main__":
    main()
