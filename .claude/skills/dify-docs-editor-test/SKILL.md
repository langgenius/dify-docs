---
name: dify-docs-editor-test
description: >
  Judge a finished draft as the docs owner would: a fresh agent reads it
  against the style guide and the reference page in its genre, marks the
  sentences that fall short, and returns a ship verdict on the work of this
  round. Runs in the pipeline's Check stage before any linter.
---

# Editor Test

The linters measure mechanics. This test measures the writing, and it only measures anything if the judge has not seen the research: a fresh sub-agent gets the draft, the style guide, the reference page, and the shape the page's type follows, and nothing else.

## Procedure

1. Agree the dispatch with the owner before sending anything: how many judges, and what each reads. A page written or rewritten whole gets its own judge, unless several pages were drafted as one topic and the marks need the cross-page view, in which case one judge reads the set. A round that changed parts of pages sends the touched pages to one judge, each with its changed sections named, or to several judges split by topic when the set is large. Pages of different genres go to different judges, because the reference page differs. One judge per page is a choice, not the default.
2. Dispatch fresh sub-agent(s) with the template below, filling `{DRAFT}` (absolute path), `{STANDARD}` (the style guide's path), `{EXEMPLAR}` (the reference page in the draft's genre: `en/cloud/use-dify/build/new-agent/overview.mdx` for a concept page, `en/cloud/use-dify/build/new-agent/build.mdx` for a task page or a reference), `{SHAPE}` (the pack's page-shape or conventions for this document type, as a path or a path with a section name, `path § Section`: the CLI pack's `SKILL.md § Page shape`, the API pack's `references/spec-conventions.md` (for a task guide, its `SKILL.md § Guide Pages`), the env-var pack's `SKILL.md § Document Structure`, or `ee-ops-docs`'s `references/deploy-template.md` / `references/admin-template.md` in `Dify-Enterprise-Docs`; for a page with no pack, or whose pack has no page-shape section, the line reads "none"; add the page's genre and depth agreed at scope, or its existing genre when the round skipped scope, to this line), and `{CHANGED}` ("the whole page", or the sections and paragraphs this round changed, named as the reader would find them; when the round's edits are scattered word-level changes, such as labels, terms, or spacing, quote the changed sentences instead, because a section named as changed makes every sentence in it this round's work). When one judge reads several pages, the page block (files 3 and 4 and the changed line) and the reply repeat per page, under the page's path. The shape file keeps the judge from marking a required table or synopsis as a fault; the language inside the structure is still judged. Put nothing else in the prompt: no fact sheet, no research, no account of what changed beyond that line, no concerns of your own, because the judge looks for whatever the prompt names and finds it again in every round. Send the template from this session: a sub-agent briefed to "run the editor test" becomes the judge, with your brief as its prompt.
3. Relay the report unedited. A mark is evidence that a sentence falls short, not an instruction for how to fix it, so check each one before proposing anything: a mark tagged `rule` against the rule's own text; a mark asking to spell out self-evident UI mechanics (such as clicking a confirm button or an obvious remove control once the surface is named) against the style guide's Repeating the UI rule; a mark whose fix would add text, or that turns on a case the unit doesn't cover yet, against the style guide's test (would this reader, here, do anything differently for it?) and the page's genre (does it belong here or on the page that owns it?); and a mark that undoes an earlier round's judgment or an owner decision, against what it shows that the earlier round didn't see, because a fresh judge reads without the rounds before it. Under the report, propose what to do with each mark, with the reason in a clause and the concrete before/after wording for any edit you propose: fix here, move to another page (name it), or decline. The owner decides on your proposals. The verdict sets the size of the fix: "Ship" needs no edits on this round's work; "Ship with light edits" fixes the approved sentences in place and closes the unit once the owner approves the wording (no return trip to the judge unless the session is unsure or the owner asks for a re-check); "Needs heavy edits" rewrites the marked units whole, from their job; and "Needs rewrite" hands the draft and the marks to whoever the Write stage gives a changed idea (a fresh drafter, or the session itself in co-writing). A `structure` mark is fixed by reworking its whole block into the form it needs, whatever the verdict, because moving the quoted sentence alone leaves the form it was marked for. After a rewrite (`Needs heavy edits`, `Needs rewrite`, or a reworked `structure` block), dispatch a new judge with the rewritten unit as the change, because the reader never sees the earlier version and a judge who read it measures the change instead of the page. Marks outside the change are the page's standing debt: propose a fix in this round or a follow-up for each, and touch none of them without the owner's decision, because on a release branch a page's debt is not this round's scope.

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
   fault; judge the sentences inside it. If the line also names the page's genre or depth,
   judge the page against them too; if it names no file, read nothing for it.
4. {DRAFT}: the page under review.
   This round changed: {CHANGED}. Read the whole page regardless: a
   sentence is judged in the context the page gives it, and a change is
   judged by whether it fits the page it landed in.

Read nothing else and run no other command.

Mark every sentence in the draft that falls short of the bar, quoting it,
with one tag each:
- transcribed: a fact stated with no reader who would ask for it here
- reason: a why-clause on an instruction the reader would have followed anyway
- interface: describes what the reader can see on screen at that moment
- dense: two separable ideas in one sentence, or a paragraph that runs past
  the point where the reader's question changed
- structure: a block whose form doesn't fit what the reader does with it
  (cases run together as prose, a judgment after the step it governs, one
  step answering several questions, needed content hidden in an accordion
  or tooltip, main-line content in a callout or an aside run into the main
  line that a callout would set apart, a rule restated at length from the
  page that owns it), or a section or paragraph out of the reader's order,
  off its heading, repeating another part of the page, or one this page's
  reader wouldn't need; quote its heading or first sentence
- vocabulary: a word from the code, the spec, or the team, not the product
- missing: a place the reader needed a judgment (what to choose, what to
  avoid, what happens if they get it wrong) and got a description. Do not
  mark omitted self-evident UI actions (confirming a dialog, or clicking an
  obvious button or icon once the surface is named) as missing or a rule
  violation; flag a missing step only when omitting it would send the reader
  to the wrong place, miss a required choice, or cause an unintended result
- rule: breaks a rule in a later section of the style guide; name the section

Then give one verdict on this round's work: Ship / Ship with light edits /
Needs heavy edits / Needs rewrite, with one sentence on what decided it.
When this round's change already meets the bar, report "none" under Marked,
in this change and return Ship — do not invent marks to fill the list. Marks
outside the change do not move the verdict; list them separately.

Do not check facts, formatting, links, or terminology. Do not rewrite. Judge
only whether this is writing the owner would put their name to.

Reply with exactly this, once per page, under the page's path:
- **Marked, in this change**: [quoted sentence — tag — five words on why; for rule, the section; for structure, the form it needs], one per line, or "none"
- **Marked, elsewhere on the page**: same form, or "none"
- **Best passage**: [the section that meets the bar, in a phrase]
- **Verdict**: [one of the four, and the deciding sentence]
```
