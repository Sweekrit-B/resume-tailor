# resume-tailor

Claude skills that build a one-page resume and a short cover letter for each job posting, using only the facts you have written down. Claude picks and orders your experience for the posting, writes the LaTeX through a generator, checks the page mechanically (one page, no wrapped bullets, nothing past the margins), and tells you which posting keywords your list doesn't cover.

| Resume | Cover letter |
|---|---|
| ![Example resume](examples/alex_rivera_resume.png) | ![Example cover letter](examples/alex_rivera_cover_letter.png) |
| [PDF](examples/alex_rivera_resume_fabrikam_backend_engineering_intern.pdf) | [PDF](examples/alex_rivera_cover_letter_fabrikam_backend_engineering_intern.pdf) |

*Alex Rivera and every employer shown are fictional. Both files were built from the templates in this repo.*

## What's included

- **`resume-tailor` skill:** adds facts to your Experience List, or builds a tailored resume plus cover letter for a posting.
- **`cover-letter` skill:** short cover letters and answers to "why this role / company / are you a good fit" questions.
- **`gen_resume.py`:** content JSON to a Jake's-template LaTeX resume, PDF only.
- **`check_resume.py`:** checks any resume PDF for page count, bottom margin, wrapped bullets and right-edge overflow.
- **`audit_resume.py`:** compares a built resume with the posting and your experience list: missing keywords the list supports, figures that don't trace to the list, and skills no job or project uses.
- **`make_cover_letter.py`:** plain text to a one-page PDF (Cambria 11 pt). Rejects em dashes and leftover `[placeholders]`.

## How it stays honest

- `experience.md` is the only source of facts. Claude never uses a number, title, date or tool that isn't in it.
- `experience.md` has one block per job or project: the header to print, whether it is used by default, the facts, and cautions next to the facts they limit. Decisions that span entries go in Global rules at the top, and uncertain items go under Open questions, which Claude won't use until you settle them.
- When a fact changes, the old line moves to `experience_archive.md` with the date and reason. Claude never reads the archive for resumes, so `experience.md` holds only current facts.
- Your standing preferences (default jobs, titles, education line, greeting) live in `profile.md` and override the skill's defaults. Personal data never goes into the skill itself.
- Claude fills only non-sensitive application fields. You upload files, answer legal, EEO and screening questions, and press Submit.

## Requirements

- `pdflatex` with `texlive-latex-extra` and `texlive-fonts-recommended`
- poppler (`pdfinfo`, `pdftotext`, `pdftoppm`)
- For cover letter PDFs: LibreOffice and `python-docx`

Debian/Ubuntu:

```bash
sudo apt install texlive-latex-extra texlive-fonts-recommended poppler-utils libreoffice-writer python3-docx
```

macOS:

```bash
brew install --cask mactex-no-gui libreoffice && brew install poppler && pip3 install python-docx
```

## Install

### Claude Code (plugin)

```bash
claude plugin marketplace add sweekrit-b/resume-tailor
```

```bash
claude plugin install resume-tailor@resume-tailor
```

### Claude Code (plain skills)

```bash
git clone https://github.com/sweekrit-b/resume-tailor.git
```

```bash
cp -r resume-tailor/skills/* ~/.claude/skills/
```

### claude.ai

Download `resume-tailor.zip` and `cover-letter.zip` from the latest GitHub release, and upload each under **Settings → Capabilities → Skills**. On claude.ai, the resume skill can only build PDFs if code execution is turned on.

## Set up your data folder

Your data lives outside the plugin, in `~/resume` by default. Set `RESUME_DIR` to use another folder:

```bash
export RESUME_DIR=~/Documents/job-search
```

Then ask Claude:

> Set up my resume folder.

Claude copies the three templates in and creates `resumes/` and `cover-letters/`. Replace the example person with your own facts. You can also paste an old resume and ask Claude to fill both files from it.

```
~/resume/
  experience.md      every fact you might put on a resume, one block per job or project
  experience_archive.md   facts you retired, kept for history and never used
  profile.md         contact details, goals, and your standing rules
  resumes/           tailored resume PDFs
  cover-letters/     cover letter PDFs
```

If the folder is a git repository, Claude pulls before each run and commits and pushes what it made. A private repo keeps your history and syncs it across machines.

## Examples

**1. Tailored resume and cover letter**

> Make me a resume for this posting: *(paste the job description)*

Output:
- `resumes/alex_rivera_resume_fabrikam_backend_engineering_intern.pdf`
- `cover-letters/alex_rivera_cover_letter_fabrikam_backend_engineering_intern.pdf`
- A short list of the bullets that lead, what was left off, posting keywords missing from your list, and eligibility risks (graduation window, sponsorship, location).

**2. Add a new fact**

> Add to my list: at Northwind I also set up alerting that cut on-call pages from 30 to 8 a week.

Claude appends the fact under Northwind Analytics with the source `(interview)`, tells you exactly what it added, and changes nothing else.

**3. Application question**

> Why do you want to work at Fabrikam? 150 words max. *(paste the posting)*

The `cover-letter` skill answers in a few sentences, leading with one specific reason from the posting. It adds one experience only if that strengthens the point.

**4. Apply to a job**

> Apply to this one for me: *(link)*

Claude builds the resume and letter for that exact posting first and shows them to you. Then it fills only the non-sensitive form fields and leaves uploads, legal questions and Submit to you.

**5. Standing preference**

> Always put the NLP lab before the solar car team.

Claude saves it to `profile.md` under Resume rules, so every future resume follows it.

## Running the tools by hand

```bash
python3 skills/resume-tailor/scripts/gen_resume.py skills/resume-tailor/templates/content.json --out-dir out
```

```bash
python3 skills/resume-tailor/scripts/check_resume.py out/alex_rivera_resume_fabrikam_backend_engineering_intern.pdf
```

```bash
python3 skills/resume-tailor/scripts/audit_resume.py out/alex_rivera_resume_fabrikam_backend_engineering_intern.pdf --posting posting.txt --list skills/resume-tailor/templates/experience.md
```

```bash
python3 skills/resume-tailor/scripts/make_cover_letter.py skills/resume-tailor/templates/letter.txt --out-dir out --name alex_rivera_cover_letter
```

`content.json` holds `header`, `education`, and an ordered list of `sections`. Each section is of kind `jobs`, `projects` or `skills`. Write `**text**` for bold. The generator escapes LaTeX special characters for you.

## Development

```bash
python3 tests/test_tools.py
```

The smoke test checks four things:
- The example resume and cover letter build.
- A two-page resume is rejected.
- A missing header is reported.
- Em dashes and `[placeholders]` in a letter are rejected.

CI runs it on every push. To release, bump `version` in `.claude-plugin/plugin.json`, then push a matching tag. The release workflow attaches one zip per skill.

```bash
git tag v1.0.0 && git push origin v1.0.0
```

## Layout

```
.claude-plugin/              plugin manifest, marketplace, icon
skills/resume-tailor/
  SKILL.md                   resume + cover letter workflow
  scripts/                   gen_resume.py, check_resume.py, audit_resume.py, make_cover_letter.py
  templates/                 resume_preamble.tex, experience.md, experience_archive.md, profile.md, content.json, letter.txt
skills/cover-letter/
  SKILL.md                   cover letters and application answers
tests/test_tools.py          smoke test
examples/                    the fictional example, built
```

## More skills

- [scientific-schematics](https://github.com/sweekrit-b/scientific-schematics): publication-quality TikZ architecture diagrams, ML pipelines and flowcharts.

## License

MIT. The resume layout is adapted from [Jake Gutierrez's resume template](https://github.com/jakegut/resume) (MIT).
