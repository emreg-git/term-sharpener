# term-sharpener

A Claude Code skill that turns a vague request into a prompt written in the vocabulary of its field, and teaches you each term as it goes.

When you don't know a field, you describe the symptom: "it looks cheap", "nobody clicks", "the workflow keeps getting stuck". People who work in that field name the cause: **tiling**, **CTR**, **timeout**. A model that gets the cause-word usually does the right job on the first try. This skill makes that translation for you.

## What it does

1. Works out which field the request belongs to (SEO, UI, video and camera, 3D, automation, marketing).
2. Looks the symptom up in that field's glossary.
3. If the request could mean different fixes, it offers 2-3 named options and waits for you to pick one.
4. Writes the sharpened prompt with the terms in **bold**, a measurable "done when" check, and what counts as failure.
5. Glosses each new term in your own language, so you can use the word yourself next time.

## Example

> **You:** The site doesn't show up on Google.
>
> **Claude:** This can mean three different things:
> - **a) indexing** (the page isn't in Google's index): it won't appear even for its exact title.
> - **b) canonical** (a duplicate page is marked as the main one): a different URL of yours shows up instead.
> - **c) cannibalization** (two of your pages compete for the same search): both appear low and swap places.
>
> I'd check a first; it's a yes/no check in Search Console. Which one fits?

Pick one and you get a ready-to-use prompt with the target page, the check to run, and a "done when" line.

Glosses follow your language. Ask in Turkish and you get `**canonical** (asıl sayfa işareti)`; ask in English and you get `**canonical** (the tag that marks the main version of a page)`.

## Install

Copy the folder into your Claude Code skills directory:

```bash
git clone https://github.com/emreg-git/term-sharpener ~/.claude/skills/term-sharpener
```

Claude picks it up when your request is vague, or when you ask it to "sharpen this prompt" or "use the right terms".

## Glossaries

| File | Field |
|---|---|
| `glossaries/seo.md` | search, Search Console metrics, local SEO, AI answers |
| `glossaries/ui.md` | layout, spacing, type, accessibility, generic-looking design |
| `glossaries/video-camera.md` | shots, light, editing, color and post |
| `glossaries/3d.md` | materials, UVs, rigging, rendering, character design |
| `glossaries/automation.md` | triggers, retries, limits, approvals |
| `glossaries/marketing.md` | conversion, niches, offers, partnerships |

Each file starts with a **Symptom → terms** table (what people say, and the terms that might be behind it), followed by the terms, one per line:

```
- **term** · short gloss · symptom it fixes
```

Add your own lines, or a new file for a new field. The glossaries grew out of real projects: every term in them was needed at least once to get a job done right.

## License

MIT
