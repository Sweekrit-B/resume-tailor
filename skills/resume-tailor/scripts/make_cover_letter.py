#!/usr/bin/env python3
"""Build a one-page cover letter (docx, then PDF) from a plain text file.

Usage:
  python3 make_cover_letter.py letter.txt --out-dir <data dir>/cover-letters \
      --name <first>_<last>_cover_letter_<company>_<position>

letter.txt: paragraphs separated by a blank line. First paragraph is the greeting
("Dear Hiring Team,"), last two are the closing ("Thanks for reading." and the name).

Format: US Letter, Cambria 11 pt, 1 inch margins, single spacing, 10 pt after each paragraph.
Checks: exactly one page, no em or en dashes, 125 to 150 words in the body (warning only).
Only the PDF is kept in --out-dir unless --keep-docx is given.
"""
import argparse, os, re, shutil, subprocess, sys, tempfile
from docx import Document
from docx.shared import Pt, Inches


def build_docx(paragraphs, path):
    d = Document()
    s = d.sections[0]
    s.page_width, s.page_height = Inches(8.5), Inches(11)
    s.left_margin = s.right_margin = Inches(1)
    s.top_margin = s.bottom_margin = Inches(1)
    st = d.styles['Normal']
    st.font.name = 'Cambria'
    st.font.size = Pt(11)
    # make sure East Asian font mapping also uses Cambria
    rpr = st.element.get_or_add_rPr()
    rfonts = rpr.find('{http://schemas.openxmlformats.org/wordprocessingml/2006/main}rFonts')
    if rfonts is not None:
        for k in ('ascii', 'hAnsi', 'eastAsia', 'cs'):
            rfonts.set('{http://schemas.openxmlformats.org/wordprocessingml/2006/main}' + k, 'Cambria')
    for i, text in enumerate(paragraphs):
        p = d.add_paragraph(text)
        pf = p.paragraph_format
        pf.space_before = Pt(0)
        pf.line_spacing = 1.0
        # tight between "Thanks for reading." and the name
        pf.space_after = Pt(0 if i == len(paragraphs) - 2 else 10)
    d.save(path)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('letter')
    ap.add_argument('--out-dir', default='.')
    ap.add_argument('--name', required=True)
    ap.add_argument('--keep-docx', action='store_true')
    a = ap.parse_args()

    raw = open(a.letter, encoding='utf-8').read().strip()
    paragraphs = [re.sub(r'\s*\n\s*', ' ', p.strip()) for p in re.split(r'\n\s*\n', raw) if p.strip()]
    text = '\n'.join(paragraphs)
    problems = []
    if '—' in text or '–' in text or ' -- ' in text:
        problems.append('contains an em dash, en dash or double hyphen (not allowed)')
    if re.search(r'\[[^\]]*\]', text):
        problems.append('contains a [bracketed placeholder]; replace it before using the letter')
    body = paragraphs[1:-2] if len(paragraphs) > 3 else paragraphs
    words = sum(len(p.split()) for p in body)
    if not 110 <= words <= 160:
        print(f'WARNING: body is {words} words (target about 125 to 150)')
    else:
        print(f'body words: {words}')

    work = tempfile.mkdtemp(prefix='cl_build_')
    docx_path = os.path.join(work, a.name + '.docx')
    build_docx(paragraphs, docx_path)
    r = subprocess.run(['soffice', '--headless', '--convert-to', 'pdf', '--outdir', work, docx_path],
                       capture_output=True, text=True)
    pdf = os.path.join(work, a.name + '.pdf')
    if not os.path.exists(pdf):
        print(r.stdout, r.stderr); sys.exit('PDF conversion failed (is LibreOffice installed?)')
    info = subprocess.run(['pdfinfo', pdf], capture_output=True, text=True).stdout
    pages = int(re.search(r'Pages:\s+(\d+)', info).group(1))
    if pages != 1:
        problems.append(f'{pages} pages (must be exactly 1)')
    os.makedirs(a.out_dir, exist_ok=True)
    shutil.copy(pdf, os.path.join(a.out_dir, a.name + '.pdf'))
    if a.keep_docx:
        shutil.copy(docx_path, os.path.join(a.out_dir, a.name + '.docx'))
    print('saved:', os.path.join(a.out_dir, a.name + '.pdf'))
    if problems:
        print('PROBLEMS:'); [print(' -', p) for p in problems]; sys.exit(1)
    print('OK: one page, no dashes')


if __name__ == '__main__':
    main()
