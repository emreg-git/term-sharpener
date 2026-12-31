# term-sharpener

![term-sharpener: a vague ask, sharpened into the terms of ten fields](assets/social-preview.png)

A Claude Code skill that turns a vague request into a prompt written in the vocabulary of its field, and teaches you each term as it goes.

When you don't know a field, you describe the symptom: "it looks cheap", "nobody clicks", "the workflow keeps getting stuck". People who work in that field name the cause: **tiling**, **CTR**, **timeout**. A model that gets the cause-word usually does the right job on the first try. This skill makes that translation for you.

## What a term changes

[![A toy-like beach house turns into a realistic one at sunrise, one term at a time](assets/demo.webp)](https://cdn.jsdelivr.net/gh/emreg-git/term-sharpener@29c01b4/assets/demo.mp4)

The same Blender scene with seven terms from the glossaries added one after another, from PBR material to golden hour. The clip above is sped up and silent; [the 43-second version has sound](https://cdn.jsdelivr.net/gh/emreg-git/term-sharpener@29c01b4/assets/demo.mp4). It shows what the words mean. It isn't output from the skill.

<sub>Waves: ["Atlantic Ocean Waves"](https://freesound.org/s/197714/) by tim.kahn, freesound.org/s/197714, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/), edited. Grass: felix.blume (CC0). Gulls: U.S. Fish and Wildlife Service (public domain).</sub>

## What it does

1. Works out which field the request belongs to (SEO, UI, video and camera, 3D, automation, marketing, audio, writing, data, photography).
2. Looks the symptom up in that field's glossary.
3. If the request could mean different fixes, it offers 2-3 named options and waits for you to pick one. If you describe a moving 3D effect (smoke, water, cloth) and don't say where it is made, it asks for the tool first.
4. Writes the sharpened prompt with the terms in **bold**, each one tied to the part it applies to, plus a measurable "done when" check, and what counts as failure.
5. If you ask for a whole 3D scene to be improved, splits the prompt into ordered stages (shape, surface, plants, light, water, air), each with a screenshot check before the next one starts.
6. Glosses each new term in your own language, so you can use the word yourself next time.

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

Inside Claude Code:

```
/plugin install term-sharpener --marketplace emreg-git/term-sharpener
```

Or from a terminal:

```bash
claude plugin marketplace add emreg-git/term-sharpener
claude plugin install term-sharpener@term-sharpener
```

Claude picks it up when your request is vague, or when you ask it to "sharpen this prompt" or "use the right terms". You can also call it directly with `/term-sharpener:term-sharpener`.

### Your own glossary

Put your own terms in `~/.claude/term-sharpener/glossary.md`, in the same line format. The skill reads that file first, so it uses the words you already know. The file can also just name the path of a glossary you keep somewhere else.

## Glossaries

All in `skills/term-sharpener/glossaries/`:

| File | Field |
|---|---|
| `seo.md` | search, Search Console metrics, local SEO, AI answers |
| `ui.md` | layout, spacing, type, accessibility, generic-looking design |
| `video-camera.md` | shots, light, editing, color and post |
| `3d.md` | materials, UVs, rigging, rendering, character design |
| `automation.md` | triggers, retries, limits, approvals |
| `marketing.md` | conversion, niches, offers, partnerships |
| `audio.md` | voice-over, podcast, music under video |
| `writing.md` | copy, prose, newsletters |
| `data.md` | analytics, spreadsheets, tests |
| `photography.md` | exposure, light, composition |

Each file starts with a **Symptom → terms** table (what people say, and the terms that might be behind it), followed by the terms, one per line. Every term has an English gloss and a Turkish one, so Turkish answers use the same wording every time:

```
- **term** · English gloss · tr: Turkish gloss · symptom it fixes
```

Add your own lines, or a new file for a new field. Most terms come from real projects, where one was needed to get a job done right. Some general terms (3D and lighting in v0.3, interface details in v0.4) were added after studying public demos.

## Does it work?

`evals/` holds 36 vague requests in English and Turkish across all ten fields. Each case says whether the right reply is a set of options or a direct prompt, and which terms it should contain. `evals/run.py` sends every case through `claude -p` twice: once with this plugin loaded and once without, both asked to "sharpen this request into a prompt". `evals/grade.py` scores the replies with plain string checks, no model judging.

First run (v0.2, Claude Sonnet, 18 Dec 2026, the 26 cases that existed then):

| | Passed | Right reply type | Expected terms present |
|---|---|---|---|
| With term-sharpener | **22 / 26** | 22 / 26 | 96% |
| Without | 10 / 26 | 12 / 26 | 81% |

Without the skill, Claude mostly asks clarifying questions, even when the cause is clear. With it, it asks when the request really could mean different things and otherwise writes the prompt. Of the four cases the skill failed, three were requests where it offered options and the case expected a prompt (a photo turning out orange, a newsletter intro nobody reads past, a face in front of a window). Asking is defensible there. The fourth was a real miss: "which of two headlines is better?" got marketing terms but not **A/B test**. The skill now also reads `data.md` whenever a request asks which version is better or whether a change worked. On a rerun of that case it named A/B test and sample size (2 of 3 expected terms), but it still asked what "better" should mean (clicks or conversions), so the case still fails on mode. The table above is from the original run, regraded in v0.4: the grader used to count lists inside a prompt as options, which had cost the "without" side two cases (it read 8 / 26 before).

v0.4 against v0.3 (24 Dec 2026, Claude Sonnet, 34 cases, three runs each): 89 / 102 passed against 87 / 102. That is within run-to-run noise, so read it as "no regression", not as a gain. In two of the three runs the replies were also checked for a line on how to verify the result: 16 of 68 with v0.4, none with v0.3.

v0.5 caps a prompt at five bold terms (25 Dec 2026, Claude Sonnet, 34 cases, three runs each, v0.4.1 and v0.5 side by side). Prompts with more than five terms went from 24 of 68 to 0 of 72, and the expected terms were still there (98% both times). Passes were 81 / 102 against 86 / 102 for v0.4.1. The 11 cases that differed were run six more times per version, and there v0.5 passed 37 / 66 against 32 / 66, so read it as noise: no regression, no gain in passes. Whether a shorter prompt gets a better result was not measured.

v0.6 stages the prompt when the request covers a whole 3D scene. To test the idea, one mountain lake request was turned into three one-shot prompts and three staged ones, and Claude Sonnet built a three.js scene from each. The author ranked the opening frames without knowing which was which. The staged scenes came 1st, 2nd and 4th of six. That is weak evidence: one request, three scenes per side, still frames only, and a second blind ranking, made by Claude, went the other way. The staged builds also took about 70% longer and used about 45% more. The rule's wording was tightened after that test, and scenes were not rebuilt with the final version.

The evals (25 Dec 2026, Claude Sonnet, three runs each, v0.5 and v0.6 side by side) show no regression: 88 / 102 passed against 78 / 102 on the 34 older cases. The rule should not affect most of those cases, so don't read the difference as a gain. The new whole-scene case came back staged in 3 of 3 runs with v0.6 and in none with v0.5. All these runs could read the author's personal glossary, so your results may differ.

v0.7 asks for the tool before writing when a moving 3D effect could be made in a game engine, Blender or an AI video model. The first wording of this rule failed the evals: it also stopped to ask about video color and audio pops, and passes on the 35 older cases dropped from 84 / 105 (v0.6) to 79 / 105. The rule was narrowed. The final wording passed 94 / 105 on the same cases (27 Dec 2026, Claude Sonnet, three runs each). It ran after v0.6, not side by side, so read that as no overall regression, not as a gain. In a separate check on five requests that don't name a tool, it asked for the tool in 15 of 15 runs. Those requests were known when the rule was narrowed, so they are not a blind test. Whether the final prompt gets a better result was not measured.

Run it yourself:

```bash
cd evals
python test_grade.py          # grader self-test, no model calls
python run.py --model sonnet  # about 70 claude -p calls
```

Add your own cases with `--cases my-cases.jsonl`; keep private ones outside the repo.

## License

MIT. The wave recording in `assets/demo.mp4` stays under CC BY 4.0.
