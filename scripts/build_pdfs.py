"""
Convert Markdown report and essay into clean, attachment-ready A4 PDFs using
Python markdown + custom Korean/academic CSS + Base64-embedded PNG figures + headless Chrome.
"""

from __future__ import annotations

import base64
import re
import subprocess
from pathlib import Path

import markdown

BASE_DIR = Path(__file__).resolve().parent.parent
CHROME = Path(r"C:\Program Files\Google\Chrome\Application\chrome.exe")
if not CHROME.exists():
    CHROME = Path(r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe")

CSS_ACADEMIC = """
@page {
  size: A4;
  margin: 18mm 16mm 18mm 16mm;
}
body {
  font-family: "Malgun Gothic", "Apple SD Gothic Neo", "Noto Sans KR", sans-serif;
  font-size: 9.6pt;
  line-height: 1.68;
  color: #1c242b;
  max-width: 100%;
  margin: 0;
  word-break: keep-all;
}
h1 {
  font-size: 15.5pt;
  line-height: 1.38;
  color: #111827;
  border-bottom: 2px solid #1f3a5f;
  padding-bottom: 8px;
  margin-top: 0;
  margin-bottom: 10px;
}
h2 {
  font-size: 12pt;
  color: #1f3a5f;
  border-left: 4px solid #1f3a5f;
  padding-left: 8px;
  margin-top: 20px;
  margin-bottom: 8px;
  page-break-after: avoid;
}
h3 {
  font-size: 10.4pt;
  color: #2c3e50;
  margin-top: 14px;
  margin-bottom: 6px;
  page-break-after: avoid;
}
p {
  margin: 0 0 8px 0;
  text-align: justify;
}
ul, ol {
  margin: 4px 0 10px 0;
  padding-left: 20px;
}
li {
  margin-bottom: 4px;
}
blockquote {
  margin: 12px 0;
  padding: 10px 14px;
  background: #f4f7fa;
  border-left: 3.5px solid #2e86c1;
  color: #2c3e50;
  font-size: 9.1pt;
}
table {
  width: 100%;
  border-collapse: collapse;
  margin: 12px 0 10px 0;
  font-size: 7.9pt;
  line-height: 1.42;
  page-break-inside: avoid;
}
th {
  background: #1f3a5f;
  color: #ffffff;
  font-weight: 700;
  padding: 6px 5px;
  border: 1px solid #1f3a5f;
  text-align: center;
}
td {
  padding: 5px 5px;
  border: 1px solid #d5dce3;
  text-align: center;
}
td:first-child {
  text-align: left;
  font-weight: 600;
}
tr:nth-child(even) td {
  background: #f8fafc;
}
figure {
  margin: 12px 0 14px 0;
  text-align: center;
  page-break-inside: avoid;
}
figure img {
  max-width: 98%;
  height: auto;
  border: 1px solid #e2e8f0;
  border-radius: 4px;
}
figcaption {
  font-size: 8.3pt;
  color: #4a5568;
  margin-top: 5px;
}
code {
  font-family: Consolas, "Malgun Gothic", monospace;
  font-size: 8.5pt;
  background: #f1f5f9;
  padding: 1px 4px;
  border-radius: 3px;
}
hr {
  border: none;
  border-top: 1px solid #d8dee6;
  margin: 14px 0;
}
a {
  color: #1d4ed8;
  text-decoration: none;
  word-break: break-all;
}
.refs ul {
  list-style: none;
  padding-left: 0;
  font-size: 8.3pt;
  line-height: 1.5;
}
.refs li {
  padding-left: 18px;
  text-indent: -18px;
  margin-bottom: 5px;
}
"""

CSS_ESSAY = CSS_ACADEMIC + """
body {
  font-size: 10.2pt;
  line-height: 1.78;
}
h1 {
  font-size: 17pt;
  border-bottom: 2.5px solid #c0392b;
}
h2 {
  font-size: 12.6pt;
  color: #922b21;
  border-left: 4px solid #c0392b;
}
th {
  background: #922b21;
  border-color: #922b21;
}
"""


def convert_inline_math_to_html(text: str) -> str:
    """Convert simple LaTeX inline formulas into clean HTML typography for Chrome PDF."""
    replacements = [
        (r"\$p < 0\.001\$", "<i>p</i> &lt; 0.001"),
        (r"\$p < 0\.05\$", "<i>p</i> &lt; 0.05"),
        (r"\$p > 0\.05\$", "<i>p</i> &gt; 0.05"),
        (r"\$p = 0\.025\$", "<i>p</i> = 0.025"),
        (r"\$p = 0\.029\$", "<i>p</i> = 0.029"),
        (r"\$p = 0\.017\$", "<i>p</i> = 0.017"),
        (r"\$p = 0\.0029\$", "<i>p</i> = 0.0029"),
        (r"\$p = 0\.0002\$", "<i>p</i> = 0.0002"),
        (r"\$p = 0\.0016\$", "<i>p</i> = 0.0016"),
        (r"\$p = 0\.0072\$", "<i>p</i> = 0.0072"),
        (r"\$p = 1\.5 \\times 10\^\{-5\}\$", "<i>p</i> = 1.5 × 10<sup>-5</sup>"),
        (r"\$p = 3\.0 \\times 10\^\{-6\}\$", "<i>p</i> = 3.0 × 10<sup>-6</sup>"),
        (r"\$p = 2\.0 \\times 10\^\{-6\}\$", "<i>p</i> = 2.0 × 10<sup>-6</sup>"),
        (r"\$\\text\{OR\} = ([0-9.]+)\$", r"OR = \1"),
        (r"\$\\chi\^2\$", "χ<sup>2</sup>"),
        (r"\$a\^\*\$", "<i>a</i>*"),
        (r"\$N \\ge 120\$", "<i>N</i> ≥ 120"),
        (r"\$\\text\{ppm\} = \\text\{mg/L\}\$", "ppm = mg/L"),
        (r"\$\\text\{LPR\} = \\text\{지방\(g\)\} / \(\\text\{SHU\} / 1000\)\$", "LPR = 지방(g) / (SHU / 1000)"),
        (r"\$\\text\{LPR\} = \\text\{Fat \(g\)\} / \(\\text\{SHU\} / 1000\)\$", "LPR = Fat (g) / (SHU / 1000)"),
        (r"\$\\text\{g/100 mL\}\$", "g/100 mL"),
    ]
    for pat, repl in replacements:
        text = re.sub(pat, repl, text)
    return text


def embed_local_images_and_clean_file_links(md_text: str) -> str:
    """Inline local PNGs as Base64 data URIs wrapped in <figure>, and turn local code/data links into clean monospace labels."""
    def img_repl(m: re.Match) -> str:
        alt, raw_path = m.group(1), m.group(2)
        if raw_path.startswith("file:///"):
            p = Path(raw_path[len("file:///"):])
        else:
            p = (BASE_DIR / raw_path).resolve()
        if p.exists():
            b64 = base64.b64encode(p.read_bytes()).decode("ascii")
            return f'\n<figure><img src="data:image/png;base64,{b64}" alt="{alt}" /><figcaption>{alt}</figcaption></figure>\n'
        return m.group(0)

    md_text = re.sub(r"!\[([^\]]*)\]\(([^)]+)\)", img_repl, md_text)
    # Replace relative data/scripts/results/md links with clean monospace filenames so PDF has no broken local links
    md_text = re.sub(r"\[([^\]]+)\]\((?:file:///[^)]+|(?:data|scripts|results)/[^)]+|[^):/]+\.md)\)", r"`\1`", md_text)
    return md_text


def render_pdf(md_path: Path, pdf_path: Path, css: str, title: str, lang: str = "ko") -> None:
    raw = md_path.read_text(encoding="utf-8")
    raw = convert_inline_math_to_html(raw)
    raw = embed_local_images_and_clean_file_links(raw)

    # Split references section for hanging-indent styling (Korean or English heading)
    ref_heading = "## 참고문헌" if "## 참고문헌" in raw else "## References"
    parts = raw.split(ref_heading, 1)
    body_html = markdown.markdown(parts[0], extensions=["tables", "fenced_code", "sane_lists"])
    refs_html = ""
    if len(parts) == 2:
        refs_md = ref_heading + parts[1]
        refs_inner = markdown.markdown(refs_md, extensions=["tables", "sane_lists"])
        refs_html = f'<section class="refs">{refs_inner}</section>'

    html = f"""<!DOCTYPE html>
<html lang="{lang}">
<head>
<meta charset="utf-8" />
<title>{title}</title>
<style>{css}</style>
</head>
<body>
{body_html}
{refs_html}
</body>
</html>
"""
    tmp_html = pdf_path.with_suffix(".tmp.html")
    tmp_html.write_text(html, encoding="utf-8")

    cmd = [
        str(CHROME),
        "--headless=new",
        "--disable-gpu",
        "--no-pdf-header-footer",
        f"--print-to-pdf={pdf_path}",
        tmp_html.as_uri(),
    ]
    res = subprocess.run(cmd, capture_output=True, text=True, timeout=60)
    tmp_html.unlink(missing_ok=True)
    if res.returncode != 0 or not pdf_path.exists():
        raise RuntimeError(f"PDF print failed: {res.stderr}")
    print(f"BUILT: {pdf_path.name} ({pdf_path.stat().st_size:,} bytes)")


def main() -> None:
    render_pdf(
        BASE_DIR / "paper_korean_ramen_spiciness.md",
        BASE_DIR / "report_jin_ramen_mild_study.pdf",
        CSS_ACADEMIC,
        "한국인의 매운 라면 선호와 진라면 순한맛의 지각된 느끼함에 관한 다학제적 정량 분석",
        lang="ko",
    )
    render_pdf(
        BASE_DIR / "paper_korean_ramen_spiciness_en.md",
        BASE_DIR / "report_jin_ramen_mild_study_en.pdf",
        CSS_ACADEMIC,
        "Lipid Load, Low Capsaicinoid Concentration, and Red-Broth Expectancy Disconfirmation",
        lang="en",
    )
    render_pdf(
        BASE_DIR / "essay_why_jin_mild_feels_greasy.md",
        BASE_DIR / "essay_jin_ramen_mild.pdf",
        CSS_ESSAY,
        "진라면 순한맛 두 봉지의 배신: 팜유, 캡사이신, 그리고 유튜브 댓글 3,643건의 반전",
        lang="ko",
    )


if __name__ == "__main__":
    main()
