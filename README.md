# kira-changelogs

What changed in each of Kira Linux's own tools. The Line shows these in Settings, under Updates, "What's new": it reads the
files from this repo's `main` branch when the page is opened, so a fixed typo is live at once.

One file per tool, newest entry first:

```json
{
  "date": "2026-12-22",
  "release": "26.12-12",
  "plain": ["What it changes for the person using the computer."],
  "technical": ["What was done, for those who want the details."]
}
```

- `release` is for flux, the base and the kernel. The others have no version numbers: their date is what counts, one entry a day at most.
- `plain`: 1 to 6 short sentences, no technical words, the most useful one first. What nobody can notice is left out.
- `technical`: 1 to 6 sentences, with the names of files, options and commands.
- An entry is pushed together with its release, not before: until it is installed, Settings shows it as "in the next update".

Run `python3 check.py` before pushing.
