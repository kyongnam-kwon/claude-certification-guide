#!/usr/bin/env python3
"""Build the Korean PDF and EPUB edition of each study guide into downloads/.

Each book is the exam's ko-guide.md followed by its ko-practice-questions.md, with
the answers shown under each question. Output: downloads/<exam>-study-guide-ko.{pdf,epub}

Needs pandoc 3 and Chrome or Chromium, like build_books.py:
    PANDOC=/path/to/pandoc CHROME=/path/to/chrome python3 scripts/build_books_ko.py
"""
import os
import re
import tempfile
from pathlib import Path

import build_books as bb
from build_books import build, run, HERE, OUT, PANDOC, CHROME

ROOT = build.ROOT
KO_REPO = "https://github.com/kyongnam-kwon/claude-certification-guide"
EDITION = "2026년 12월판"
FOLDER = {"cca-f": "ccar-f"}  # bank name -> folder name
KO_FONT = '"Malgun Gothic", "Apple SD Gothic Neo", "Noto Sans KR", '


def korean_css(text):
    """Put Korean fonts in front of every font stack."""
    text = re.sub(r"(font-family:\s*)", r"\1" + KO_FONT, text)
    text = re.sub(r"(font:\s*[^;]*?/[\d.]+\s+)", r"\1" + KO_FONT, text)
    rule = "body { word-break: keep-all; overflow-wrap: break-word; } th { white-space: nowrap; }\n"
    return text.replace("</style>", rule + "</style>") if "</style>" in text else text + "\n" + rule


def absolute_links(text, folder):
    def fix(m):
        label, target = m.group(1), m.group(2)
        if target.startswith(("http://", "https://", "mailto:", "#")):
            return m.group(0)
        if target.startswith("./ko-practice-questions.md"):
            anchor = target.split("#", 1)[1] if "#" in target else "practice-questions"
            return f"[{label}](#{anchor})"
        if target.startswith("./ko-guide.md"):
            return f"[{label}]({target[len('./ko-guide.md'):] or '#'})"
        path = os.path.normpath(os.path.join(folder, target.split("#")[0])).replace("\\", "/")
        anchor = "#" + target.split("#", 1)[1] if "#" in target else ""
        kind = "tree" if target.endswith("/") or "." not in os.path.basename(path) else "blob"
        return f"[{label}]({KO_REPO}/{kind}/main/{path}{anchor})"
    return re.sub(r"\[([^\]]+)\]\(([^)\s]+)\)", fix, text)


def practice(folder):
    text = (ROOT / folder / "ko-practice-questions.md").read_text(encoding="utf-8")
    text = re.sub(r"<details>\s*<summary>(.*?)</summary>", r"**\1**", text)
    text = text.replace("</details>", "")
    text = text.replace("해설을 펼치기 전에 먼저 답을 고르세요.", "정답과 해설은 각 문제 바로 아래에 있습니다. 먼저 답을 고른 뒤 확인하세요.")
    return '<a id="practice-questions"></a>\n\n' + text


def front_page(bank):
    return (
        '<section class="cover-page">\n'
        f'<p class="kicker">Claude Certification Guide · {EDITION}</p>\n'
        f'<p class="code">{bank["code"]}</p>\n'
        f'<p class="name">{bank["name"]}</p>\n'
        '<p class="what">완벽 학습 가이드 · 연습 문제 30개와 해설 포함</p>\n'
        '<div class="facts">\n'
        f'<p>전체 모의고사: <a href="{bank["cert_page"]}">{bank["cert_page"].replace("https://", "")}</a></p>\n'
        f'<p>한국어판 원본과 업데이트: <a href="{KO_REPO}">{KO_REPO.replace("https://", "")}</a></p>\n'
        '</div>\n'
        '<p class="legal">MIT 라이선스. 원저작: Preporato (영문판), 한국어 번역판. Anthropic과 제휴, 보증, 후원 관계가 없으며 Claude는 Anthropic, PBC의 상표입니다. '
        '시험 관련 사실은 2026년 12월 기준이며, Anthropic Partner Academy가 공식 기준입니다.</p>\n'
        '</section>\n\n'
    )


def build_pdf(exam, bank, body_md, tmp):
    src, html = tmp / f"{exam}-ko.md", tmp / f"{exam}-ko.html"
    css = (HERE / "book.css").read_text(encoding="utf-8").replace(
        "__FOOTER__", f"{bank['code']} 학습 가이드 · 전체 모의고사: {bank['cert_page'].replace('https://', '')}")
    (tmp / "book-ko.css").write_text(korean_css(css), encoding="utf-8")
    src.write_text(front_page(bank) + body_md, encoding="utf-8")
    run([PANDOC, "-f", "gfm", "-t", "html5", "--standalone", "--embed-resources",
         "--metadata", f"title={bank['code']} 학습 가이드", "--metadata", "lang=ko",
         "--css", str(tmp / "book-ko.css"), "-o", str(html), str(src)])
    out = OUT / f"{exam}-study-guide-ko.pdf"
    run([CHROME, "--headless", "--no-sandbox", "--disable-gpu", "--no-pdf-header-footer",
         f"--print-to-pdf={out}", html.as_uri()], stdout=bb.subprocess.DEVNULL, stderr=bb.subprocess.DEVNULL)
    return out


def build_cover(exam, bank, tmp):
    page = korean_css((HERE / "cover.html").read_text(encoding="utf-8"))
    page = (page.replace("__CODE__", bank["code"]).replace("__NAME__", bank["name"])
            .replace("__EDITION__", EDITION)
            .replace("The complete study guide, with 30 practice questions and an answer key", "완벽 학습 가이드<br>연습 문제 30개와 해설 포함 · 한국어판")
            .replace("github.com/preporato/claude-certification-guide", KO_REPO.replace("https://", ""))
            .replace('lang="en"', 'lang="ko"'))
    path, png = tmp / f"{exam}-ko-cover.html", tmp / f"{exam}-ko-cover.png"
    path.write_text(page, encoding="utf-8")
    run([CHROME, "--headless", "--no-sandbox", "--disable-gpu", "--hide-scrollbars",
         f"--screenshot={png}", "--window-size=1600,2400", path.as_uri()], stdout=bb.subprocess.DEVNULL, stderr=bb.subprocess.DEVNULL)
    return png


def build_epub(exam, bank, body_md, tmp):
    src = tmp / f"{exam}-ko-epub.md"
    src.write_text(body_md, encoding="utf-8")
    css = tmp / "epub-ko.css"
    css.write_text(korean_css((HERE / "epub.css").read_text(encoding="utf-8")), encoding="utf-8")
    out = OUT / f"{exam}-study-guide-ko.epub"
    run([PANDOC, "-f", "gfm", "-t", "epub3", "--toc", "--toc-depth=2", "--split-level=1",
         "--epub-cover-image", str(build_cover(exam, bank, tmp)), "--css", str(css),
         "--metadata", f"title={bank['code']} 학습 가이드: {bank['name']}",
         "--metadata", "author=Preporato (한국어 번역)",
         "--metadata", "lang=ko-KR",
         "--metadata", "rights=MIT license. Not affiliated with Anthropic.",
         "--metadata", f"description={EDITION}. 완벽 학습 가이드와 연습 문제 30개, 해설. 전체 모의고사: {bank['cert_page']}",
         "-o", str(out), str(src)])
    return out


def main():
    OUT.mkdir(exist_ok=True)
    with tempfile.TemporaryDirectory() as t:
        tmp = Path(t)
        for exam in build.EXAMS:
            folder = FOLDER.get(exam, exam)
            bank = build.load_bank(exam)
            guide = (ROOT / folder / "ko-guide.md").read_text(encoding="utf-8")
            body = absolute_links(guide.rstrip() + "\n\n" + practice(folder), folder)
            pdf = build_pdf(exam, bank, body, tmp)
            epub = build_epub(exam, bank, body, tmp)
            print(f"{pdf.name} ({pdf.stat().st_size // 1024} KB), {epub.name} ({epub.stat().st_size // 1024} KB)")


if __name__ == "__main__":
    main()
