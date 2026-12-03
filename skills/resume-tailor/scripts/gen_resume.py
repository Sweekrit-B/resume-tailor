#!/usr/bin/env python3
"""Build a one-page Jake's-template LaTeX resume (PDF only) from a content JSON file.

Usage:
  python3 gen_resume.py content.json --out-dir <data dir>/resumes

The .tex and build files stay in a temporary build folder. Only the PDF is copied
to --out-dir, named from "output_name" in the JSON (lowercase, underscores).
After compiling it runs check_resume.py (1 page, bottom <= 752 pt, no wrapped bullets).
"""
import argparse, json, os, re, shutil, subprocess, sys, tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from check_resume import check  # noqa: E402

TEMPLATE = os.path.join(HERE, '..', 'templates', 'resume_preamble.tex')

HEADER_FIELDS = ('phone', 'email', 'linkedin', 'github', 'site')


def esc(s):
    s = s.replace('\\', '\\textbackslash{}')
    for a, b in [('&', '\\&'), ('%', '\\%'), ('$', '\\$'), ('#', '\\#'), ('_', '\\_')]:
        s = s.replace(a, b)
    return s


def tex(s):
    """Escape plain text; **bold** becomes \\textbf; R-squared and rho become math."""
    s = esc(s)
    s = s.replace('R²', '$R^2$').replace('ρ', '$\\rho$')
    return re.sub(r'\*\*(.+?)\*\*', lambda m: '\\textbf{' + m.group(1) + '}', s)


def header_tex(h):
    """Name on top, then whichever of phone/email/linkedin/github/site are given, joined by |."""
    if not h or not h.get('name'):
        sys.exit('content JSON needs a "header" with at least a "name"')
    items = []
    for k in HEADER_FIELDS:
        v = h.get(k)
        if not v:
            continue
        if k == 'phone':
            items.append(esc(v))
        elif k == 'email':
            items.append('\\href{mailto:%s}{\\underline{%s}}' % (v, esc(v)))
        else:
            url = v if v.startswith('http') else 'https://' + v
            items.append('\\href{%s}{\\underline{%s}}' % (url, esc(v.split('://')[-1])))
    return ("\n{\\centering\n    \\textbf{\\Large \\scshape %s} \\\\ \\vspace{1pt}\n"
            "    \\scriptsize %s\n\\par}\n") % (esc(h['name']), ' $|$ '.join(items))


def education_tex(e):
    return (
        "\n\\section{Education}\n  \\resumeSubHeadingListStart\n"
        "    \\educationSubheading\n      {%s}{%s}\n"
        "    \\educationSubSubheading\n      {%s}{%s}\n"
        "  \\resumeSubHeadingListEnd\n"
    ) % (esc(e['school']), e['dates'], esc(e['degree']), esc(e['location']))


def skills_tex(sec):
    rows = ["    \\textbf{%s}{: %s}" % (esc(k), esc(v)) for k, v in sec['rows']]
    return (
        "\n\\section{%s}\n \\begin{itemize}[leftmargin=0in, label={}]\n    \\small{\\item{\n%s\n    }}\n \\end{itemize}\n"
        % (esc(sec.get('title', 'Technical Skills')), ' \\\\\n'.join(rows))
    )


def jobs_tex(sec):
    out = ["\n\\section{%s}\n  \\resumeSubHeadingListStart\n" % esc(sec['title'])]
    for e in sec['entries']:
        if e.get('loc'):
            out.append("\n    \\resumeSubheading\n      {%s}{%s}\n      {%s}{%s}\n      \\resumeItemListStart\n"
                       % (esc(e['title']), e['dates'], esc(e['org']), esc(e['loc'])))
        else:
            out.append("\n    \\resumeSubheadingNoLoc\n      {%s}{%s}{%s}\n      \\resumeItemListStart\n"
                       % (esc(e['title']), esc(e['org']), e['dates']))
        for b in e['bullets']:
            out.append("        \\resumeItem{%s}\n" % tex(b))
        out.append("      \\resumeItemListEnd\n")
    out.append("\n  \\resumeSubHeadingListEnd\n")
    return ''.join(out)


def projects_tex(sec):
    out = ["\n\\section{%s}\n    \\resumeSubHeadingListStart\n" % esc(sec.get('title', 'Projects'))]
    for p in sec['entries']:
        nm = esc(p['name'])
        if p.get('url'):
            nm = "\\href{%s}{\\underline{%s}}" % (p['url'], nm)
        out.append("      \\resumeProjectHeading\n          {\\textbf{%s} $|$ \\emph{%s}}{}\n          \\resumeItemListStart\n"
                   % (nm, esc(p['tech'])))
        for b in p['bullets']:
            out.append("            \\resumeItem{%s}\n" % tex(b))
        out.append("          \\resumeItemListEnd\n\n")
    out.append("    \\resumeSubHeadingListEnd\n")
    return ''.join(out)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('content')
    ap.add_argument('--out-dir', default='.')
    ap.add_argument('--build-dir', default=None)
    a = ap.parse_args()
    c = json.load(open(a.content, encoding='utf-8'))
    lo, hi = c.get('bullet_range', [95, 120])

    # bullet length report (plain length, bold markers removed)
    bad = 0
    for sec in c['sections']:
        for e in sec.get('entries', []):
            for b in e['bullets']:
                n = len(b.replace('**', ''))
                flag = '' if lo <= n <= hi else '   <-- OUT OF RANGE'
                bad += bool(flag)
                print(f'{n:4d}  {b}{flag}')
    print('bullets outside', (lo, hi), ':', bad, '(a warning only; the page check below is what matters)')

    tpl = open(TEMPLATE, encoding='utf-8').read()
    parts = [tpl, '\n\\begin{document}\n', header_tex(c.get('header')), education_tex(c['education'])]
    skills_rows = 0
    for sec in c['sections']:
        k = sec['kind']
        if k == 'skills':
            parts.append(skills_tex(sec)); skills_rows = len(sec['rows'])
        elif k == 'jobs':
            parts.append(jobs_tex(sec))
        elif k == 'projects':
            parts.append(projects_tex(sec))
        else:
            sys.exit('unknown section kind: ' + k)
    parts.append('\n\\end{document}\n')
    body = ''.join(parts)

    build = a.build_dir or tempfile.mkdtemp(prefix='resume_build_')
    os.makedirs(build, exist_ok=True)
    name = c['output_name']
    texfile = os.path.join(build, name + '.tex')
    open(texfile, 'w', encoding='utf-8').write(body)
    r = subprocess.run(['pdflatex', '-interaction=nonstopmode', '-halt-on-error', name + '.tex'],
                       cwd=build, capture_output=True, text=True)
    pdf = os.path.join(build, name + '.pdf')
    if r.returncode or not os.path.exists(pdf):
        print(r.stdout[-1500:]); sys.exit('pdflatex failed (see log above)')
    probs, info = check(pdf, skills_rows or None)
    print(info)
    os.makedirs(a.out_dir, exist_ok=True)
    dest = os.path.join(a.out_dir, name + '.pdf')
    shutil.copy(pdf, dest)
    print('saved:', dest)
    if probs:
        print('PROBLEMS (fix the content and rebuild):')
        for p in probs:
            print(' -', p)
        sys.exit(1)
    print('OK: one page, no wraps, within margins. Look at the page image before sending.')


if __name__ == '__main__':
    main()
