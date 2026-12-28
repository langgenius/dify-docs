---
name: dify-docs-editor-test
description: >
  Judge a finished draft as the docs owner would: a fresh agent reads it
  against the style guide and the reference page in its genre, marks the
  sentences that fall short, and returns a ship verdict on the work of this
  round. Runs in the pipeline's Check stage before any linter.
---

# Editor Test

The linters measure mechanics. This test measures the writing, and it only measures anything if the judge has not seen the research. A fresh sub-agent gets the draft, the style guide, the reference page, and the shape the page's type follows, and nothing else.

## Procedure

1. **Dispatch automatically** (pause to confirm grouping with the owner only on large multi-page sets): a page written or rewritten whole gets its own judge, unless several same-genre pages were drafted as one topic and need a cross-page view; partial edits across same-genre pages go to one judge with each page's changed sections named; different genres go to different judges.
2. **Send the template below verbatim** with `{DRAFT}` (absolute path), `{STANDARD}` (`writing-guides/style-guide.md`), `{EXEMPLAR}` (`en/cloud/use-dify/build/new-agent/overview.mdx` for concept, `en/cloud/use-dify/build/new-agent/build.mdx` for task or reference), `{SHAPE}` (the pack's shape file or section plus agreed genre and depth: `dify-cli-docs/SKILL.md § Page shape`, `dify-docs-api-reference/references/spec-conventions.md` or `SKILL.md § Guide Pages`, `dify-docs-env-vars/SKILL.md § Document Structure` and `references/style-overrides.md`, `ee-ops-docs/references/{deploy,admin}-template.md`; when no shape file applies, such as `dify-docs-guides`, write `no shape file; <genre>, <depth>`), and `{CHANGED}` (`the whole page`, named sections, or quoted sentences for scattered word edits). When one judge reads several pages, repeat items 3–4 and the reply block per page under each page's path. Include nothing else (no research, no summary, no concerns of your own).
3. **Curate before presenting**: check each mark against the rule's text, the owner's prior scope decisions, and the `Repeating the UI` filter, then merge valid findings with the fact-check and reader test into one decision list (`Must fix / Suggested tweaks / Filtered out`, with before/after wording and trade-offs). Show raw judge quotes only where helpful for a judgment call.
   - Verdict and re-run contract (coordinated by `dify-docs-write` S7 step 3): default is **1 pass** (`Ship` needs no edits; `Ship with light edits` fixes approved sentences in place with 0 re-runs). Auto re-run **at most 1 fresh judge** (with `{CHANGED}` narrowed to the rewritten unit) only after an agent-authored substantial rewrite (`Needs rewrite`, `Needs heavy edits`, or a delegated multi-paragraph/`structure` reshape). Never auto re-run on owner-authored wording; if Round 2 still fails, stop and surface remaining marks to the owner.

## Dispatch prompt

```text
You are the editor of a documentation set, reading a draft the way its owner
would before deciding whether it can ship.

Read exactly these files, in this order:
1. {STANDARD}: the whole style guide. Its opening section, "What a Good
   Page Does", is the standard; the sections after it are the rules a
   page also has to meet.
2. {EXEMPLAR}: a page the owner wrote. It calibrates register and judgment
   about what to leave out; the standard in file 1 is the authority. Do not
   copy it; measure against it.
Then, for each page under review:
3. {SHAPE}: the conventions this kind of page follows (its sections, tables,
   synopsis blocks), given as a file or as one named section of a file;
   read only that section. A structure the conventions require is not a
   fault; judge the sentences inside it. If the line also names the page's
   genre or depth, judge against them too; if it names no file, read
   nothing for it.
4. {DRAFT}: the page under review.
   This round changed: {CHANGED}. Read the whole page regardless so you
   judge each change in context.

Read nothing else and run no other command.

Mark only sentences or blocks that genuinely fall short of the bar, quoting
them with one tag each:
- mental-model: the opening doesn't make clear what this is, a section slips
  out of the simple mental model into code/implementation framing, or the
  reader can't clearly tell parallel options apart
- transcribed: a fact or why-clause that neither supports the mental model
  nor changes what the reader does or decides
- interface: describes what the reader already sees on screen at that moment
- dense: two separable ideas crammed into one sentence, or a paragraph that
  runs past a topic turn
- structure: a block whose form doesn't fit what the reader does (e.g.,
  cases run together as prose, a judgment after the step it governs, needed
  content hidden in an accordion, main-line content in a callout, or a
  section out of the reader's order or off its heading); quote its heading
  or first sentence
- vocabulary: a word from code, spec, or internal jargon rather than the
  product
- missing: a place the reader needed a judgment (what to choose, what to
  avoid, what happens if they get it wrong) and got only a description. Do
  not mark omitted self-evident UI actions (confirming a dialog, clicking an
  obvious button once the surface is named)
- rule: breaks a hard product rule in the style guide (Permission
  Requirements, Paid Feature Callouts, Starting surfaces and UI verbs,
  Limits and quotas, or Organize and Present the Content's one-home rule)
  or creates clearly stiff prose; name the section. Do not nitpick a single
  natural passive-voice sentence or flag a prerequisite/constraint sentence
  that protects the reader from a real mistake.

Then give one verdict on this round's work: Ship / Ship with light edits /
Needs heavy edits / Needs rewrite, with one sentence on what decided it.
When this round's change already meets the bar, report "none" and return
Ship, rather than inventing marks to fill the list. For untouched parts of
the page, report only serious errors or direct contradictions with this
round's change; skip standing style debt.

Do not check facts, formatting, links, or terminology. Do not rewrite.

Reply with exactly this, once per page, under the page's path:
- **Marked, in this change**: [quoted sentence — tag — short reason], one per line, or "none"
- **Marked, elsewhere on the page**: serious errors or contradictions only, or "none"
- **Best passage**: [the section that meets the bar, in a phrase]
- **Verdict**: [one of the four, and the deciding sentence]
```
