#!/usr/bin/env python3
"""Audit a built resume against the posting and the Experience List.

Usage:
  python3 audit_resume.py resume.pdf --posting posting.txt --list experience.md

Reports three things:
  1. Keyword coverage: hard-skill terms in the posting, and whether the resume uses each
     one in a dated role or project bullet, only in the skills block, or not at all
     (and, if missing, whether the Experience List could support it).
  2. Numbers: every figure in a bullet must trace to the Experience List (rounding within 1%
     is accepted). Anything else is printed for a manual check.
  3. Defensibility: skills-block items that no job or project in the list ever uses. Expect
     interview questions on these; prepare a talking point or drop them.
Exit code is always 0: this is a report for a person, not a gate.
"""
import argparse, re, subprocess

# canonical term -> regex of accepted spellings (case-insensitive). Recruiter Boolean search
# matches exact text, so the report also says which spelling the posting used.
TERMS = {
    'Python': r'python', 'Java': r'\bjava\b', 'C++': r'c\+\+|c/c\+\+', 'C#': r'c#',
    'JavaScript': r'javascript|\bjs\b', 'TypeScript': r'typescript', 'SQL': r'\bsql\b',
    'Go': r'\bgolang\b', 'Rust': r'\brust\b', 'Kotlin': r'kotlin', 'Bash': r'\bbash\b|shell script',
    'object-oriented programming': r'object[- ]oriented|\boop\b',
    'data structures and algorithms': r'data structures|algorithms',
    'machine learning': r'machine learning|\bml\b', 'deep learning': r'deep learning|neural network',
    'artificial intelligence': r'\bai\b|artificial intelligence', 'LLM': r'\bllms?\b|large language model',
    'generative AI': r'generative ai|genai', 'agents': r'\bagent(s|ic)?\b', 'RAG': r'\brag\b|retrieval[- ]augmented',
    'NLP': r'\bnlp\b|natural language', 'computer vision': r'computer vision|object detection',
    'PyTorch': r'pytorch', 'TensorFlow': r'tensorflow', 'scikit-learn': r'scikit[- ]learn|sklearn',
    'Hugging Face': r'hugging ?face', 'large datasets': r'large datasets?|big data|large-scale data',
    'model evaluation': r'evaluat', 'responsible AI': r'responsible ai',
    'GitHub Copilot': r'copilot', 'Claude Code': r'claude code', 'AI coding tools': r'ai tools|ai-assisted|ai coding',
    'cloud': r'\bcloud\b', 'AWS': r'\baws\b', 'Azure': r'azure', 'Google Cloud': r'google cloud|\bgcp\b',
    'Docker': r'docker', 'Kubernetes': r'kubernetes|\bk8s\b', 'CI/CD': r'ci/cd|continuous integration',
    'distributed systems': r'distributed', 'microservices': r'microservice', 'REST APIs': r'\brest\b|\bapis?\b',
    'databases': r'database|postgres|mysql|mongodb', 'Linux': r'linux|unix', 'Git': r'\bgit\b|github',
    'testing': r'\btest(ing|s)?\b', 'debugging': r'debug', 'observability': r'observab|telemetry|monitoring',
    'reliability': r'reliab', 'performance': r'performance|latency|throughput', 'security': r'secur',
    'scalability': r'scal(e|able|ability|ing)', 'Agile': r'agile|scrum', 'code review': r'code review',
    'requirements': r'requirement', 'stakeholders': r'stakeholder', 'data pipelines': r'pipeline|\betl\b',
    'Spark': r'\bspark\b', 'statistics': r'statistic', 'A/B testing': r'a/b test',
}


def pdf_sections(pdf):
    """Split the resume text layer into {HEADING: text} using the uppercase section headings."""
    text = subprocess.run(['pdftotext', pdf, '-'], capture_output=True, text=True).stdout
    secs, cur = {'HEADER': []}, 'HEADER'
    for line in text.splitlines():
        s = line.strip()
        # The name line is uppercase too: stay in HEADER until a real section heading appears.
        if s and s.isupper() and len(s) > 4 and not re.search(r'\d', s) and (
                cur != 'HEADER' or re.search(r'EDUCATION|EXPERIENCE|SKILL|PROJECT|RESEARCH|LEADERSHIP', s)):
            cur = s; secs[cur] = []
        else:
            secs[cur].append(s)
    return {k: '\n'.join(v) for k, v in secs.items()}


def list_parts(path):
    """Experience List text, split into the skills section and everything else."""
    t = open(path, encoding='utf-8').read()
    m = re.search(r'^## Skills$(.*?)^## ', t, re.M | re.S)
    skills = m.group(1) if m else ''
    usable = '\n'.join(l for l in t.splitlines() if 'SUPERSEDED' not in l)
    return usable, usable.replace(skills, '') if skills else usable


def to_num(tok):
    tok = tok.replace(',', '').rstrip('+%x')
    mult = 1
    if tok[-1:] in 'KkMm':
        mult = 1000 if tok[-1] in 'Kk' else 1_000_000
        tok = tok[:-1]
    try:
        return float(tok) * mult
    except ValueError:
        return None


NUM = r'\d[\d,]*(?:\.\d+)?[KkM]?\+?%?x?'


def number_traces(tok, list_nums, list_text):
    bare = tok.replace(',', '').rstrip('+%x')
    if bare in list_text.replace(',', ''):
        return True
    v = to_num(tok)
    if v is None or v == 0:
        return True
    return any(abs(n - v) <= 0.01 * max(abs(n), abs(v)) for n in list_nums)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('pdf')
    ap.add_argument('--posting', required=True)
    ap.add_argument('--list', required=True)
    a = ap.parse_args()

    posting = open(a.posting, encoding='utf-8').read().lower()
    secs = pdf_sections(a.pdf)
    skills_key = next((k for k in secs if 'SKILL' in k), None)
    skills_txt = secs.get(skills_key, '')
    edu_txt = secs.get('EDUCATION', '')  # coursework counts, but less than a dated bullet
    body = '\n'.join(v for k, v in secs.items() if k not in (skills_key, 'HEADER', 'EDUCATION'))
    full_list, roles_list = list_parts(a.list)

    print('1. KEYWORD COVERAGE (terms the posting uses)')
    rows = {'in bullets': [], 'skills or coursework only': [], 'MISSING, list supports it': [], 'missing, not in list': []}
    for term, rx in TERMS.items():
        if not re.search(rx, posting, re.I):
            continue
        if re.search(rx, body, re.I):
            rows['in bullets'].append(term)
        elif re.search(rx, skills_txt + '\n' + edu_txt, re.I):
            rows['skills or coursework only'].append(term)
        elif re.search(rx, full_list, re.I):
            rows['MISSING, list supports it'].append(term)
        else:
            rows['missing, not in list'].append(term)
    for k, v in rows.items():
        print(f'  {k} ({len(v)}): ' + (', '.join(v) if v else '-'))

    print('\n2. NUMBERS NOT FOUND IN THE EXPERIENCE LIST (check by hand)')
    list_nums = [n for n in (to_num(t) for t in re.findall(NUM, full_list)) if n is not None]
    odd = []
    for line in body.splitlines():
        for tok in re.findall(NUM, line):
            if not number_traces(tok, list_nums, full_list):
                odd.append(f'  {tok:>8}  in: {line[:90]}')
    print('\n'.join(odd) if odd else '  none: every figure traces to the list')

    print('\n3. DEFENSIBILITY (skills no job or project in the list uses)')
    items = []
    for line in skills_txt.splitlines():
        if ':' in line:
            line = line.split(':', 1)[1]
        items += [i.strip() for i in re.split(r',(?![^()]*\))', line) if i.strip()]
    weak = []
    for it in items:
        core = re.sub(r'\s*\(.*?\)', '', it).split('/')[0].strip()
        if not core:
            continue
        pat = re.escape(core)
        if not re.search(pat, full_list, re.I):
            weak.append(f'  {it}: NOT in the Experience List at all, remove it')
        elif not re.search(pat, roles_list, re.I):
            weak.append(f'  {it}: only in the list\'s skills section, prepare a talking point')
    print('\n'.join(weak) if weak else '  none: every skill is used in a job or project')


if __name__ == '__main__':
    main()
