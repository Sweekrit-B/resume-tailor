---
name: resume-tailor
description: "Tailor a one-page LaTeX resume (Jake's template, PDF) and a short cover letter to a specific job posting, using only facts from the user's Experience List; or add new facts to that list. Use when the user asks for a tailored resume, a resume for a job, a cover letter plus resume, wants to apply to a posting, or wants to add something to their experience list."
---

# resume-tailor

Builds a one-page resume and a cover letter for one job posting from the user's own Experience List, checks the page mechanically, and never invents a fact.

## Data folder

All personal data lives in the user's data folder, never inside this skill:

```
<data dir>/
  experience.md      the ONLY source of facts
  profile.md         contact details, goals, and the user's standing rules
  resumes/           tailored resume PDFs
  cover-letters/     cover letter PDFs
```

Find it in this order: `$RESUME_DIR` if set; a folder the user named earlier in the conversation; `~/resume` if it exists. Otherwise ask where it is.

**First run.** If the folder has no `experience.md`, offer to set it up. Copy `templates/experience.md` and `templates/profile.md` from this skill's folder into it, and create `resumes/` and `cover-letters/`. Then ask the user to replace the example person with their own facts, or offer to fill both files from an old resume they paste or attach. Lines taken from an old resume get the source word `(resume)`.

**Git (optional).** If the data folder is a git repository, run `git -C <data dir> pull --rebase` before reading. After writing, commit only the files this run made or changed, with `resume: <company> <position>` or `list: <what changed>`, and push. If the push fails, report the error and leave the commit local.

If the user invokes the skill with no request, ask exactly one question: "Do you want to add something to your experience list, or do you want a resume for a job?"

## Rules that override everything

- **Facts.** Every bullet, number, title, date, tool and skill traces to a line in `experience.md`. Lines tagged `[SUPERSEDED, do not use]` are never used. The RESOLVED BY YOU section wins over older lines. Items in STILL OPEN are not used until the user settles them; say so when one would have helped.
- **Standing rules.** The `Resume rules` and `Cover letter rules` sections of `profile.md` win over the defaults in this skill (default entries, titles, education line, greeting, and so on).
- **Never** claim experience, tools, clearance, work authorization, citizenship or availability that the files do not state. Never disclose gaps or write "I don't have X".
- **Never** answer legal attestations, EEO, or screening questions for the user unless they supply the answers.

## ADD MODE

Append what the user tells you to `experience.md`: plain-text lines under the right employer, project or section, with the source word `(interview)`. If a new fact replaces an old one, tag the old line `[SUPERSEDED, do not use]` and record the decision in RESOLVED BY YOU. Tell the user exactly what you added. Change nothing else. Never embellish or round a number.

## RESUME MODE: always a resume plus a cover letter

One posting at a time. If the user gives two, ask which first. Work from the posting text, never a title alone. If a link cannot be read, ask the user to paste it.

### Default structure (one page)

1. Header (from `profile.md` Contact)
2. Education
3. Experience: 2 to 3 jobs
4. Research & Student Teams: 1 to 2 entries. Drop the section or fold it into Projects when it adds nothing for this posting. Name the heading after what is present: "Research", "Student Teams" or "Research & Student Teams".
5. Projects: 2 to 3
6. Technical Skills: 4 labeled lines tailored to the posting

No professional summary. Add coursework only when the posting asks for it: at most 2 lines, generic course names, no course codes.

### Pipeline

1. **Read the posting.** Note keywords, required and preferred experience, and eligibility: graduation window, work authorization or sponsorship, clearance, return-to-school rules, location or on-site requirements.
2. **Choose content** from `experience.md` only. Order entries, bullets, projects and skills by relevance to this posting. Use the user's default entries from `profile.md` unless the posting calls for others.
3. **Write a content JSON** in a scratch folder. Start from `templates/content.json` in this skill. The order of `sections` sets the order on the page. Section kinds are `jobs`, `projects` and `skills`. Write `**text**` for bold.
4. **Build:** `python3 <skill dir>/scripts/gen_resume.py content.json --out-dir <data dir>/resumes`. It compiles in a temporary folder, copies only the PDF out, and runs the page checks.
5. **Verify.** The script checks for exactly one page, bottom of text at or under 752 pt, no wrapped bullets, no wrapped skills lines, and nothing past the right margin. Then render it with `pdftoppm -r 80 -png -singlefile <pdf> <scratch>/page` and look at the image yourself. Fix any problem in the JSON and rebuild. Never shrink spacing or fonts to make it fit.
6. **Cover letter.** Write it (see COVER LETTER), save it as `letter.txt` in scratch, and build it with `python3 <skill dir>/scripts/make_cover_letter.py letter.txt --out-dir <data dir>/cover-letters --name <first>_<last>_cover_letter_<company>_<position>`.
7. **Commit and push** if the data folder is a git repository. Then give the user both paths.
8. **Summarize** in one short list: which bullets lead, what was left off, posting keywords that are missing from `experience.md`, and eligibility risks. Missing keywords are things to add to the list if they are true, never things to claim.

File names: lowercase with underscores. Use `<first>_<last>_resume_<company>_<position>` for resumes (the `output_name` in the JSON) and `<first>_<last>_cover_letter_<company>_<position>` for cover letters. Never overwrite a PDF from another posting. Never reuse one posting's resume for another.

## BULLET FORMULA

Every bullet = strong verb + technical mechanism + scale + measured result, on one line of about 95 to 120 characters at 10 pt.
- Past tense, verb first. Use present tense for roles that run to Present.
- Bold only key numbers and posting terms, one or two per bullet.
- No tool-list bullets: a stack of tool names is not an outcome. No vague lines such as "built maintainable components" unless nothing stronger exists.
- No em dashes. Write R-squared as `R²`.
- 3 bullets per job by default. Add a 4th only when it states a distinct fact. Projects get at least 2 bullets.
- Each fact appears once on the page. No employer or project appears in two sections. When one piece of work could be a job or a project, use it as one of them, never both.

### Projects

Pick one that proves fundamentals (built from scratch, systems, algorithms), one that proves depth in the posting's core area, and one matched to the posting's domain.

### Skills

Use 4 labeled lines with items only from the SKILLS section of `experience.md`. Drop tools the posting does not care about. Pick labels by role, for example:
- Backend: Languages, Backend & Cloud, Data, Concepts
- ML: Languages, ML & Data, Cloud & Platform, Concepts
- PM: Program & Product, Tools & Methods, Data & Analytics, Languages & Systems

Fill each line toward the right margin without wrapping.

### Page space

Fill leftover space with distinct extra bullets or entries, not wider spacing. Do not cut a bullet that fits just because it is a little less relevant. Cut only when space requires it. If the page runs over, remove the weakest bullet, or a job's 4th bullet, first.

## COVER LETTER

Always write one in resume mode. Keep it to about 125 to 150 words, one page (Cambria 11 pt, 1 inch margins, built by the script). Use this structure unless `profile.md` says otherwise:

```
Dear Hiring Team,

<1-2 sentences: who the user is (profile.md summary line) and the specific reason this role interests them, tied to the posting.>

<2-3 short paragraphs naming the most relevant roles or projects and what the user did, with real numbers from experience.md. When the posting names required experience, lead with the most directly relevant one.>

Thanks for reading.

<Full name>
```

Keep it short and plain. No AI-sounding lines, no filler adjectives, no em dashes, no `[placeholders]` (the script refuses them). If a humanizer skill is installed, run the letter through it without making it longer. For a short "why this role" answer without a resume, use the `cover-letter` skill instead.

## APPLICATIONS

When the user asks you to apply to a posting, run RESUME MODE for that exact posting first, show them both files, and only then start the application.
- Fill only non-sensitive fields.
- The user uploads files, answers legal, EEO and screening questions, and presses Submit.
- If you cannot fill the form, give a short field-by-field checklist instead.
- For job-site profiles (company career portals), use the same facts, titles and dates as the resume. Flag any estimate the user has not confirmed, such as years of experience.

## AFTER EACH RUN

If the user's feedback is a standing preference ("always put X first", "never use that title"), add it to `profile.md` under Resume rules or Cover letter rules. Do not edit this skill for personal preferences.

## Requirements

- `pdflatex` with `texlive-latex-extra` and `texlive-fonts-recommended`
- `pdfinfo`, `pdftotext`, `pdftoppm` (poppler)
- For cover letters: Python `python-docx` and LibreOffice (`soffice`) to convert to PDF

If a tool is missing, tell the user the install command for their OS rather than working around it.
