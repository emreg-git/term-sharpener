---
name: term-sharpener
description: Turns a vague request into a prompt written in the vocabulary of the field it belongs to (SEO, UI, video and camera, 3D, automation, marketing, audio, writing, data, photography). Each technical term comes with a short plain-language gloss in the user's language. If the request could mean several different fixes, it first offers 2-3 named options. Use it when someone gives a fuzzy brief or complaint ("make it more cinematic", "the site doesn't show up on Google", "the workflow keeps getting stuck", "it looks AI-made"), asks to "sharpen", "add the right terms to" or "make this prompt more professional", or before you write a prompt for another tool or model.
---

# Term Sharpener

People who don't know a field describe the symptom: "it looks cheap", "nobody clicks", "it's slow". Professionals name the cause: **tiling**, **CTR**, **bottleneck**. A model given the cause-word does the right job on the first try. This skill turns symptom language into cause language and teaches the words along the way.

## Steps

1. **Find the field.** Match the request to one or more glossaries in `glossaries/`: `seo.md`, `ui.md`, `video-camera.md`, `3d.md`, `automation.md`, `marketing.md`, `audio.md`, `writing.md`, `data.md`, `photography.md`. If none fit, use your own knowledge of the field and say that no glossary covered it.
   - **Measurement goes to `data.md` too.** If the request asks which of two versions is better, whether a change worked, or whether a number is real, also read `data.md`, whatever the object is (a headline, a page, an ad, an email). The object picks the first glossary; how to measure it comes from `data.md`.
2. **Read the glossary.** Start with its "Symptom → terms" table. Take terms from the glossary first. Only add a term from outside it if you are confident it is standard in that field. Glossary lines carry a ready Turkish gloss after `tr:`; use it for Turkish speakers instead of translating the English one.
   - **Personal glossary:** if `~/.claude/term-sharpener/glossary.md` exists, read it too. It may hold the user's own terms, or a path to their main glossary file. Personal terms and glosses come first, because they are the words this user already knows.
3. **Decide: ask, or diagnose inside the prompt.**
   - **Ask** when the possible causes lead to different *goals* and only the user knows which one they mean. Taste and intent are like that: "more cinematic" can mean light, depth or color, and only the user can say which. Group the candidate terms into 2-3 options, one option per distinct fix (terms that fix the same thing go in one option). Name each option with its term(s) and the gloss inline, and say in one line what would be true if it is that one. Mark the option you would check first and why. Then stop and wait.
   - **Diagnose inside the prompt** when the causes differ but the goal is the same and the cause can be found by inspection. "The workflow sends some emails twice" is one example: the goal is always "exactly once", and the run history shows whether it is a **retry** or a double **trigger**. Make finding the cause the prompt's first step.
   - **Ask for the tool** only when all three are true: the request is about a moving 3D effect or part (smoke, water, cloth, a tail), nothing in it says or implies where that is made, and no row in the 3D symptom table matches it. Then ask one short question that names the 2-3 likely tools (a game engine, Blender, an AI video model) and stop; write no prompt yet. In every other case, including video, audio and any symptom the glossary covers, don't stop for the tool: write the prompt and make checking the tool its first step if it matters.
   - **Follow up** when the user comes back with what is still wrong ("better, but the fire still looks like plastic"). Don't rewrite the whole prompt. Write a short one with the one or two terms that fix the leftover symptom, the part they apply to, and a line saying everything else stays as it is.
   - **Stage it** when the user says the whole 3D scene should be improved, or names three or more parts of it that look wrong. A complaint about the overall look that names no parts ("my scene looks fake", "it looks like an old game") is not enough: that is still an **Ask**. To stage, write one prompt split into ordered stages, and leave out a stage the scene doesn't need: shape, surface, plants, light, water, air and glow. Each stage names the one to three terms that fix that part, at most five, tied to the object they change, and ends with a screenshot that must pass before the next stage starts. The limit of five terms counts per stage, not for the whole prompt.
   - Otherwise the request is clear: go to step 4.
4. **Write the sharpened prompt** in a code block, in the user's language, with the terms kept in their field form. It contains:
   - the goal, in one sentence;
   - the field terms that pin the job down, each one in **bold** and tied to the part it applies to and the result it should give there: "**edge wear** on the plank ends, so they look chipped" instead of "add **edge wear**". If the user didn't say which part, use the part where the symptom shows; a missing part is never a reason to offer options;
   - what must be true when it is done. Use a measurable check where the field has one (**CTR**, **average position**, render **samples**, **timeout**). Where it has none, use an observable one ("side-by-side with the reference, the shadows match"). If you don't know the number, write `[target?]`;
   - how to check it, in one line, when the tool that gets the prompt can see its own result: render a frame, open the page at 390 px, run the workflow once, then fix what fails before calling it done;
   - what counts as failure;
   - what must stay as it is: only what the user said must be kept exactly. Never add "sizes, layout and alignment stay the same" on your own, not even when you narrow the job to one fix, because the fix may need them (a title that has to shrink on a phone). If the risk is a redesign, write this scope and nothing stricter: "Keep the current style and content, add no new elements. Size and layout may change where the fix needs it."
5. **Gloss the new terms** under the block: one line each, `**term** (short meaning in the user's language)`. Skip terms the user already used correctly. After an options round, gloss only the terms that the options didn't already explain. Under a staged prompt, gloss only the five terms the user is least likely to know.
6. **Stop there** unless the user said to go ahead. When they only asked for a prompt, the sharpened prompt is the whole deliverable.

## Rules

- Write the glosses in the user's language, and keep the terms themselves in the form the field uses (usually English). A Turkish speaker gets `**canonical** (asıl sayfa işareti)`; an English speaker gets `**canonical** (the tag that marks the main version of a page)`.
- A gloss is short, about 4 to 12 words. It says what the thing is, not why it matters.
- Don't stack jargon. Bold and gloss at most 5 terms in a prompt (in a staged prompt, bold at most 5 per stage and gloss at most 5 in all): the ones that name the cause or the fix. Write settings, parameters and API names as plain `code` without a gloss, and describe everything else in everyday words. Count the bold terms before you send; if there are more than 5, cut.
- Don't invent terms or numbers. If a measurable target is unknown, write `[target?]` and ask.
- Breaking down a reference ("make it look like this"): split it into light, material and texture, color and post, and framing. Ask the user to mark each one **same**, **change** or **doesn't matter** before writing the prompt. If the user gives a style word with no reference ("cinematic", "premium"), offer the options from step 3 and ask whether they have a reference image.
- Glossary sections marked *opinionated* hold taste calls, not standard vocabulary. Present them as one view, not as field fact.
- After two or more rounds of revisions on the same job, say which term would have finished it in one round, so the user can use it next time.

## Adding terms

Users extend the glossaries by adding lines to the right file:

```
- **term** · English gloss · tr: Turkish gloss · symptom it fixes
```

The `tr:` part is optional; add another language the same way (`de: ...`).

Add a row to the file's "Symptom → terms" table when a new everyday complaint maps to terms. Don't add a term that is already in the same file. The same term may appear in two fields when it means something there. Make a new file in `glossaries/` for a new field and list it in step 1.

## Example

User: "Our site doesn't show up on Google."

Response:

> This can mean three different things:
> - **a) indexing** (the page isn't in Google's index at all): it won't appear even for its exact title.
> - **b) canonical** (a duplicate page is marked as the main one): a different URL of yours shows up instead.
> - **c) cannibalization** (two of your pages compete for the same search): both appear, low and swapping places.
>
> I'd check a first: it is a yes/no check in Search Console's URL Inspection. Which one fits?

After the user picks a:

```
Check why /pricing is not appearing in Google search. Use Search Console's URL Inspection to confirm its **indexing** status and the reason if it is excluded (noindex, robots.txt block, **canonical** pointing elsewhere, crawl not yet done). Check that the page is in the **sitemap** and has at least one **internal link**. Done when: the page shows "URL is on Google", and it appears for its exact title within 14 days. Failure: changing page content before the indexing cause is known.
```

- **sitemap** (a file that lists your pages for search engines)
- **internal link** (a link from one of your own pages to another)
