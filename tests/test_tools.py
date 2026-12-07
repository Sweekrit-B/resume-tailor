#!/usr/bin/env python3
"""Smoke test for the resume and cover-letter tools.

Run with: python3 tests/test_tools.py
Needs pdflatex and poppler. The cover-letter checks also need python-docx and
LibreOffice (soffice); they are skipped with a message if either is missing.
"""
import copy
import importlib.util
import json
import pathlib
import shutil
import subprocess
import sys
import tempfile

ROOT = pathlib.Path(__file__).resolve().parent.parent
SKILL = ROOT / "skills" / "resume-tailor"
SCRIPTS = SKILL / "scripts"
CONTENT = SKILL / "templates" / "content.json"
LETTER = SKILL / "templates" / "letter.txt"


def run(script, *args):
    return subprocess.run([sys.executable, str(SCRIPTS / script), *map(str, args)],
                          capture_output=True, text=True)


def test_resume(tmp):
    r = run("gen_resume.py", CONTENT, "--out-dir", tmp)
    assert r.returncode == 0, r.stdout + r.stderr
    assert "OK: one page" in r.stdout, r.stdout
    name = json.loads(CONTENT.read_text())["output_name"]
    assert (tmp / f"{name}.pdf").stat().st_size > 0
    assert not list(tmp.glob("*.tex")), "only the PDF should be copied out"
    print("ok   example resume builds and passes the page checks")


def test_audit(tmp):
    name = json.loads(CONTENT.read_text())["output_name"]
    posting = tmp / "posting.txt"
    posting.write_text("Backend intern: Python, Go, Kubernetes, distributed systems, CI/CD.")
    r = run("audit_resume.py", tmp / f"{name}.pdf", "--posting", posting,
            "--list", SKILL / "templates" / "experience.md")
    assert r.returncode == 0, r.stdout + r.stderr
    for part in ("1. KEYWORD COVERAGE", "2. NUMBERS", "3. DEFENSIBILITY"):
        assert part in r.stdout, r.stdout
    assert "Kubernetes" in r.stdout.split("missing, not in list")[1].splitlines()[0], r.stdout
    numbers = r.stdout.split("2. NUMBERS")[1].split("3. DEFENSIBILITY")[0]
    assert "none: every figure traces" in numbers, "header contact details must not be audited: " + numbers
    print("ok   audit reports keywords, numbers and skills against the example list")


def test_overflow_is_caught(tmp):
    c = json.loads(CONTENT.read_text())
    c["output_name"] = "overflow"
    jobs = c["sections"][0]["entries"]
    jobs.extend(copy.deepcopy(jobs) * 2)  # far more than one page
    f = tmp / "overflow.json"
    f.write_text(json.dumps(c))
    r = run("gen_resume.py", f, "--out-dir", tmp)
    assert r.returncode == 1 and "pages (must be exactly 1)" in r.stdout, r.stdout
    print("ok   a two-page resume is rejected")


def test_header_required(tmp):
    c = json.loads(CONTENT.read_text())
    del c["header"]
    f = tmp / "noheader.json"
    f.write_text(json.dumps(c))
    r = run("gen_resume.py", f, "--out-dir", tmp)
    assert r.returncode == 1 and '"header"' in r.stderr, r.stdout + r.stderr
    print("ok   missing header is reported")


def test_cover_letter(tmp):
    if not shutil.which("soffice") or importlib.util.find_spec("docx") is None:
        print("skip cover letter checks (needs soffice and python-docx)")
        return
    r = run("make_cover_letter.py", LETTER, "--out-dir", tmp, "--name", "letter")
    assert r.returncode == 0, r.stdout + r.stderr
    assert (tmp / "letter.pdf").stat().st_size > 0
    print("ok   example cover letter builds on one page")

    bad = tmp / "bad.txt"
    bad.write_text(LETTER.read_text().replace("Thanks for reading.", "[Closing line here] — thanks."))
    r = run("make_cover_letter.py", bad, "--out-dir", tmp, "--name", "bad")
    assert r.returncode == 1, r.stdout
    assert "placeholder" in r.stdout and "dash" in r.stdout, r.stdout
    print("ok   placeholders and em dashes are rejected")


def main():
    with tempfile.TemporaryDirectory() as d:
        tmp = pathlib.Path(d)
        test_resume(tmp)
        test_audit(tmp)
        test_overflow_is_caught(tmp)
        test_header_required(tmp)
        test_cover_letter(tmp)


if __name__ == "__main__":
    main()
