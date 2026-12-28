---
name: dify-docs-reader-test
description: >
  Post-writing verification from the reader's perspective. Invoke after
  completing any documentation task to simulate a real user reading the
  document for the first time.
---

# Reader Experience Test

Verify a finished document by having a clean-context sub-agent read it as the target reader, with no access to the source material, the codebase, or the writing conversation.

## Procedure

1. **Get the persona.** Copy the reader persona verbatim from the task's rule pack (`dify-docs-guides`, `dify-docs-env-vars`, `dify-docs-api-reference`, `dify-cli-docs`, or `ee-ops-docs`). If none applies, ask the owner.
2. **Scope and dispatch automatically** (pause to confirm grouping only on large multi-page sets): run only on **new pages** and **whole-page or whole-flow rewrites** (skip catalog/schema files such as `environments.mdx` row edits or `openapi_service.json`, localized single-section edits to untouched pages, 1–2 sentence corrections, and carries). Send one reader per standalone page, or one reader for a short sequential topic group sharing one persona. Never tell the reader what changed.
3. **Dispatch fresh sub-agent(s)** with only the template below (`{PATHS}` as absolute file paths on disk, `{PERSONA}` verbatim). Include nothing else—no source material, no code paths, no summary, no concerns of your own.
4. **Curate before presenting**: test every finding against the style guide's reader-value test, `Repeating the UI`, and the page's genre, then merge genuine gaps with the fact-check and editor test into one decision list (`Must fix / Suggested tweaks / Filtered out`) for the owner.
5. **Re-run contract (coordinated by `dify-docs-write` S7 step 3)**: run **1 pass only** by default (never loop until `Clear`). Re-run **at most 1 fresh sub-agent** (never reuse the previous one) solely after a whole-page `Needs rewrite` that changed task sequence or overall framing; otherwise present remaining gaps to the owner.

## Dispatch prompt template

```text
You are testing a documentation page by reading it as a first-time reader.

Read exactly these files, each whole, one at a time:
{PATHS}

Do not read any other file, search the repository or the web, or run any
other command. Everything you may use is in those files.

You are this reader:

{PERSONA}

Read each document once, top to bottom, as this person. Picture yourself
looking at the live product interface as you read: obvious on-screen
controls, confirmation dialogs, and routine platform flows (like testing or
publishing a canvas draft) don't need to be spelled out on every page.

Answer three focused questions for each document:
1. After the opening, do I immediately grasp what this is, what it does,
   and when to use it?
2. If I open the product right now to do this task, where would I genuinely
   get stuck, guess the wrong option, miss an invisible prerequisite, or
   hit a counter-intuitive result?
3. Which sentences tell me something I can already see on screen or don't
   need to decide anything, and would be better cut?

Do not review style or formatting, fact-check against other sources, or
rewrite anything.

Reply with exactly this structure, once per file, under the file's path:

- **Real blockers / blind spots**: [specific places where I would get stuck, choose wrong, or hit an unexpected result, or "none"]
- **Unclear mental model or terms**: [unclear purpose, positioning, or unexplained product terms, or "none"]
- **Can be cut**: [sentences that repeat the UI or add no decision value, or "none"]
- **Verdict**: Clear / Minor gaps / Needs revision
```
