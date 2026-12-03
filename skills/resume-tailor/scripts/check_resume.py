#!/usr/bin/env python3
"""Check a resume PDF: one page, bottom margin, wrapped bullets, right-edge overflow.

Usage: python3 check_resume.py resume.pdf [--skills-lines N]
Exit code 0 when everything passes, 1 otherwise.
"""
import re, subprocess, sys, collections

MAX_BOTTOM = 752.0   # points; letter page is 792 tall
RIGHT_LIMIT = 612 - 30


def run(cmd):
    return subprocess.run(cmd, capture_output=True, text=True).stdout


def check(pdf, skills_lines=None):
    problems = []
    info = run(['pdfinfo', pdf])
    pages = int(re.search(r'Pages:\s+(\d+)', info).group(1))
    if pages != 1:
        problems.append(f'{pages} pages (must be exactly 1)')
    bbox = run(['pdftotext', '-bbox', pdf, '-'])
    words = re.findall(
        r'<word xMin="([\d.]+)" yMin="([\d.]+)" xMax="([\d.]+)" yMax="([\d.]+)">(.*?)</word>', bbox)
    words = [(float(a), float(b), float(c), float(d), t) for a, b, c, d, t in words]
    if not words:
        return ['no text found'], {}
    max_y = max(w[3] for w in words)
    max_x = max(w[2] for w in words)
    if max_y > MAX_BOTTOM:
        problems.append(f'bottom of text at {max_y:.1f} pt (limit {MAX_BOTTOM})')
    if max_x > RIGHT_LIMIT:
        problems.append(f'text reaches x={max_x:.1f} pt (limit {RIGHT_LIMIT})')
    # group words into lines by their bottom edge (superscripts and bullets sit slightly off)
    ws = sorted(words, key=lambda w: w[3])
    groups = []
    for w in ws:
        if groups and abs(w[3] - groups[-1][0]) < 4.5:
            groups[-1][1].append(w)
        else:
            groups.append([w[3], [w]])
    ordered = [sorted(g[1]) for g in groups]
    # bullet lines start with a bullet glyph; wrapped continuations start indented with no bullet
    bullet_x = None
    wraps = []
    for ln in ordered:
        first = ln[0]
        if first[4] in ('•', '∙', '•'):
            bullet_x = first[0]
            text_x = ln[1][0] if len(ln) > 1 else None
            continue
        if bullet_x is not None and first[0] > bullet_x + 6:
            wraps.append(' '.join(w[4] for w in ln)[:70])
    if wraps:
        problems.append('wrapped bullet continuation lines: ' + ' | '.join(wraps))
    if skills_lines is not None:
        txt = [' '.join(w[4] for w in ln) for ln in ordered]
        try:
            i = next(k for k, t in enumerate(txt) if t.lower().startswith('technical skills'))
            n = 0
            for t in txt[i + 1:]:
                if re.match(r'(experience|research|projects|education)\b', t, re.I):
                    break
                n += 1
            if n != skills_lines:
                problems.append(f'skills block has {n} lines, expected {skills_lines} (a skills line wrapped)')
        except StopIteration:
            pass
    return problems, {'pages': pages, 'bottom_pt': round(max_y, 1), 'right_pt': round(max_x, 1)}


if __name__ == '__main__':
    if len(sys.argv) < 2:
        print(__doc__); sys.exit(2)
    sl = None
    if '--skills-lines' in sys.argv:
        sl = int(sys.argv[sys.argv.index('--skills-lines') + 1])
    probs, info = check(sys.argv[1], sl)
    print(info)
    if probs:
        print('PROBLEMS:'); [print(' -', p) for p in probs]; sys.exit(1)
    print('OK: one page, no wraps, within margins')
