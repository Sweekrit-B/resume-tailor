---
name: cover-letter
description: "Write a short, specific cover letter or a concise answer to application questions like \"why do you want this role\", \"why this company\" or \"why are you a good fit\", using only facts from the user's Experience List and profile. Use when the user asks for a cover letter, a job application answer, or help explaining their interest in or fit for a position, even if they just paste a job posting. For a full tailored resume plus letter, use resume-tailor instead."
---

# cover-letter

Short, concrete application writing built from the user's real experience and the specifics of one role.

## Sources

Read both files from the user's data folder (`$RESUME_DIR` if set, else `~/resume`, else ask; same folder as the `resume-tailor` skill):
- `experience.md`: the only source of facts. Follow its "How to use this file" section: Global rules first, then each entry's Facts and Cautions. Items under Open questions are not used until the user settles them. Never use `experience_archive.md`, which holds retired lines.
- `profile.md`: the user's motivations, target roles, values, and cover letter rules. Its rules win over the defaults here.

If neither file exists, ask the user to paste their resume or background, and offer to set up the folder with the `resume-tailor` skill.

For each application you need:
1. Job title
2. Company
3. Job description text (pasted, a readable link, or a summary)

If any is missing, ask for all missing ones in one short question. Never guess a company or invent requirements.

## Cover letter

Use the structure in `profile.md` if it has one. Otherwise:

```
Dear Hiring Team,

<1-2 sentences: who the user is and one specific reason this role interests them.>

<2-3 short paragraphs or lines: the most relevant roles or projects, what the user did, real numbers, and why each matters for this job.>

Thanks for reading.

<Full name>
```

- **Reason:** tie it to something concrete in the posting: the problem space, stack, mission or team. Never write generic enthusiasm such as "I'm passionate about technology". Ground it in the user's real motivation from `profile.md` only when that is true for this role.
- **Experience:** pick by domain match to the posting, not by recency or prestige. Describe only what the files say. Add one clause on why each item is relevant.
- **Length:** about 125 to 150 words. It should be readable in under a minute.
- **Style:** plain and short. No filler adjectives, no em dashes, no lines that sound generated. Never disclose gaps or say "I don't have X". Make no claims about work authorization, clearance or availability unless `profile.md` states them. If a humanizer skill is installed, run the text through it without making it longer.

Give the letter in chat. If the user wants a PDF, save the text as `letter.txt` and build it with the `resume-tailor` skill's `scripts/make_cover_letter.py` into `<data dir>/cover-letters/`.

## "Why this role / company" and similar questions

Answers go straight into an application field, so:
1. Lead with the specific reason tied to the posting, held to the same bar as above.
2. Add one relevant experience only if it strengthens the point.
3. Keep it to a few sentences, or within the field's word limit. No greeting or sign-off.

Apply the same approach to "why are you a good fit", "why should we hire you" and "describe a challenge": real facts from the files, tied tightly to the question, short.

## Afterwards

If the user mentions a new fact about their work, offer to add it to `experience.md` with the source word `(interview)`. If they mention a new preference, goal or value, add it to `profile.md`. Do not keep personal facts in this skill.
