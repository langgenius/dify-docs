---
name: dify-docs-write
description: >
  The entry point for writing or revising any documentation in this repo:
  user guides, deployment pages, plugin-dev pages, API specs, the env-var
  reference, CLI pages. Triggers: "write docs for X", "document X",
  "update this page", "fix/correct this doc", "rewrite/optimize X",
  "add a page for X".
---

# Writing Dify Documentation

The deliverable is a page a reader can use, accurate against the shipped product, built around a simple mental model that stays clear from top to bottom, and carrying only what helps the reader understand, act, or decide. The standard is the style guide, above all "What a Good Page Does", calibrated beside the two reference pages it names. The checks catch what a reader pass can miss; passing them is a floor, not the standard.

The owner approves pre-write alignment, walks the English draft, and decides curated check findings. Keep stops to three high-value decisions: pre-write alignment at S4, English review and curated S7 findings leading to freeze, and PR confirmation. Handle internal orchestration (drafter splits, check dispatches, straightforward CJK fixes) automatically unless a large multi-page project warrants checking first.

Each stage below names what it reads. Read at the stage, not before, so the drafting turn holds the standard and the facts rather than check procedures.

## Route

Pick the rule pack from the target path (most specific match wins). When the target repo carries an `AGENTS.md`, its repo-wide rules apply on top. A page with no pack skips every pack read below, and the guides alone govern it. When a pack and the guides disagree, the guides win, over this skill too.

| Target path | Rule pack |
|---|---|
| `en/self-host/deploy/configuration/environments.mdx` | `dify-docs-env-vars` |
| `en/{cloud,self-host}/use-dify/`, `en/self-host/deploy/`, `en/develop-plugin/` | `dify-docs-guides` |
| `{en,zh,ja}/api-reference/` | `dify-docs-api-reference` |
| `en/cli/` | `dify-cli-docs` |
| `Dify-Enterprise-Docs/{lang}/{X.Y.x}/deploy/`, `…/administer/` | `ee-ops-docs` (in that repo) |
| `Dify-Enterprise-Docs/{lang}/{X.Y.x}/use/`, `…/develop/plugins/` | `dify-docs-guides` |
| `Dify-Enterprise-Docs/{lang}/{X.Y.x}/develop/api/` | `dify-docs-api-reference` |
| `Dify-Enterprise-Docs/{lang}/{X.Y.x}/develop/cli/` | `dify-cli-docs` |
| any other path | none; the writing guides govern |

Read now: `writing-guides/style-guide.md`; the pack's reader and vocabulary sections; the glossary rows for the surfaces in scope (`writing-guides/glossary.md`, by UI label, not the whole file).

## Understand and align (S1–S4)

Read now: `writing-guides/index.md` § "Syncing the Dify codebase safely"; the pack's procedures labeled S2 and S3; `references/task-analysis.md`.

For a feature in no release, run `.agents/skills/dify-docs-new-feature/SKILL.md`, which layers its additions on these stages.

**S1–S2 (Verify against shipped reality).** Pin the code ref first (for a pre-release feature, the development branch the user names) and verify every claim there. Existing docs go stale, so a rewrite re-checks everything it keeps. Code presence is not a working feature either. Confirm behavior by testing it or tracing it in code from input to what the user sees, including every field read along the way. For new or changed UI interactions, test in a live or local environment when available rather than relying on code reading alone. Anything inferred short of a full trace or live test, or whose source you cannot reach, stays off the page and is marked `UNVERIFIED` in the alignment brief and PR description. Claims about every case ("only", exhaustive lists) require reading the code that enumerates them; advice ("raise it when…") requires tracing the outcome and any other limits on its path.

Scale research depth to what changed for the reader:

- **Correction** (wrong fact or renamed label, unchanged reader task): verify the disputed claim and record the evidence; skip S3/S4 alignment, apply the edit in place, and go straight to S7 so the checked diff is presented ready to freeze.
- **Changed behavior or targeted gap**: run `dify-docs-feature-research` at targeted depth on the touched surfaces.
- **New capability, new page, rewrite, or positioning change**: run `dify-docs-feature-research` in full, including community reports and the pack's S2 discovery (recording "no match" too).

Published pages show what has shipped (for example, an Enterprise version's published pages in `Dify-Enterprise-Docs`). Check the repo that can settle a doubt before listing it as an open question. For a `use-dify` page, both audience copies are in scope when the feature exists in both; shared improvements land in both and audience-specific blocks stay per copy (`dify-docs-guides` has the rules).

**S3–S4 (Align before drafting, Stop 1).** Using `references/task-analysis.md`, align with the owner on one concise pre-write brief before any prose is drafted:

- The simple mental model (1–2 plain sentences) that anchors the page from start to bottom.
- Real user tasks and information architecture (pages, nav placement, sibling entry points, genre, and depth). For a port into another tree, scope from the feature's full footprint in the source tree with an include, adapt, or exclude line per file.
- Two-tier questions: **must-cover friction points** (typically 3–5 invisible prereqs, unexplained choices, counter-intuitive consequences, or adjacent-feature splits) and **borderline candidates** (at most 2–3 one-liners for the owner to keep or cut), plus explicit exclusions, `UNVERIFIED` claims, `ui-finding`s, and `product-gap`s.
- For targeted edits to existing prose, show concrete before/after wording beside each reason instead of a full brief.

Stop for owner approval before drafting.

## Draft and review (S5)

Read now: `references/research-summary.md`; the pack's S5 sections and any references they name.

One drafting track governs all new pages, rewrites, and substantial edits: **clean Drafter → owner walk**. The session that did the research never drafts a new page or full-section rewrite, because code vocabulary and tool output pollute the prose. Only small targeted edits (a sentence or two, or carries of verified prose) are edited in place by the main session.

1. **Write the research summary** (`references/research-summary.md`) from the verified S2 facts and approved S4 decisions, leading with the agreed mental model and explicit exclusion lists.
2. **Dispatch a clean Drafter** with only the reader block, the research summary, `writing-guides/style-guide.md`, `writing-guides/formatting-guide.md`, `references/drafting-turn.md`, the genre reference page (`en/cloud/use-dify/build/new-agent/overview.mdx` for concept, `en/cloud/use-dify/build/new-agent/build.mdx` for task or reference), and the pack's S5 sections and references. Include no raw code or research logs. The Drafter may read linked and sibling pages for continuity, drafts the page whole, and performs one self read-back per `references/drafting-turn.md` before returning. For a new page (or an existing page missing one or whose purpose changed), write the frontmatter `description` last, from the finished page.
3. **Check cross-page continuity** on the target branch for overlap, contradiction, or links promising content that lives only on an unmerged branch.
4. **Sequence the owner walk with S7** so Stop 2 stays crisp:
   - **Short pages, targeted edits, and 1-line corrections**: run S7 English checks first (handling any pre-Stop-2 recovery per S7 step 3), then present the English draft or diff, curated S7 findings, and clean linter status together in one stop whose approval freezes English.
   - **Long or complex pages**: walk the draft section by section with the owner before running S7, then present curated S7 findings once so owner approval freezes English (re-stopping before S6 only if S7 fixes trigger an agent rewrite or alter reader steps).
5. **Apply edits cleanly**: fix a fact, label, or 1–2 sentence patch in place after reading back the whole modified paragraph against "What a Good Page Does"; route any multi-paragraph or `structure` reshape to a clean Drafter rather than patching in the research-polluted main session. When the owner asks for a specific change, keep the rest of their approved wording intact and present any extra suggestion separately with its reason.

## Check English (S7, Stop 2)

Read now: `writing-guides/formatting-guide.md`; the pack's procedures labeled S7.

Every docs edit, including a 1-line correction made outside the full pipeline, runs the applicable checks below before being presented as ready to freeze (process docs are exempt). Run the English pass before translating, because any post-translation English change sends its sentences back through translation. (The API pack edits all three specs together at S5 and uses `parity_check` in place of the translation pass.)

For dual-copy `use-dify` work (`cloud` ↔ `self-host`) in the same PR, run full S7 on one primary audience copy first, freeze the shared prose, then derive the sibling copy and scope its S7 checks to the adapted audience-specific blocks (plus full `dify-docs-format-check` on both). When a round carries verified text from another audience copy or edition (such as CE → Enterprise), scope `editor-test` and `translation-test` to adapted sentences only (skipping both when none changed), fact-check adapted claims plus any carried claim whose target code pin differs or whose source PR recorded no fact-check, and fix any fault found in carried text on the source page in the same pass so copies do not drift.

1. **Run checks in parallel automatically** (pause to confirm grouping only on large multi-page sets):
   - **Fact-check**: dispatch a fresh agent with the page, changed units, pinned ref, codebase path, upstream PRs, the pack's S2 procedures, and `writing-guides/index.md` § "Syncing the Dify codebase safely". It verifies every claim and reader instruction this round wrote or changed against code at the pin, a test it runs, or upstream PR text, treating unsourced general-knowledge claims (failure causes, "typical" values) as mismatches. Where a pack's S7 verifier already audits claims against code (such as `dify-docs-api-reference`'s independent code audit), it stands in for the claims it covers.
   - **`dify-docs-editor-test`**: a fresh agent judges mental-model continuity, writing quality, and hard style-guide rules.
   - **`dify-docs-reader-test`**: a fresh first-time reader flags real blockers, blind spots, and text that can be cut. Run only on **new pages** and **whole-page or whole-flow rewrites**; skip on catalog/schema files (`environments.mdx` row edits, `openapi_service.json`), localized single-section edits to untouched pages, 1–2 sentence corrections, and carries.
2. **Curate and present once**: check fact-check findings against the research summary's `background:` and `Not on this page` lists so excluded internal mechanics don't re-enter via patches, and shrink before qualifying — if an unstated exception doesn't change what the reader does or decides, narrow or remove the over-broad promise instead of appending a code branch; add the exception (in product terms, never internal states or mechanics) only when acting without it would cause a real mistake. For an `editor-test` `transcribed` mark, weigh whether the fact genuinely changes what the reader does or decides: cut it rather than merely paraphrasing an internal detail, or keep and tie it to the reader's task when the blind judge missed real context. Read each whole modified paragraph back against "What a Good Page Does" before drafting `before/after` wording. Present one combined decision list grouped into **Must fix** (fact mismatches and real blockers), **Suggested tweaks** (each with trigger, before/after wording, and trade-off), and **Filtered out** (every dropped mark listed individually with a one-line reason, never bundled or silently skipped, so the owner can recover it).
3. **Re-run matrix (single source of truth across S7)**:
   - **Deterministic gates** (`dify-docs-format-check`, `dify-docs-terminology-check`, pack S7 verifiers): always re-run after every edit until clean (clean terminology leaves only Dead glossary rows).
   - **Fact-check**: re-run whenever an edit adds, removes, or alters a product claim, condition, or reader step (including linter or terminology fixes that change steps rather than label strings). Verify each changed qualifier against code with exact `file:line` citations and scan the containing section and page tables for internal contradiction. When re-checking prose simplified after an editorial pass, scope the check to outright false claims or contradictions rather than flagging intentionally omitted backend branches that the page no longer promises. Reuse the prior Fact-Checker thread only for local claim tweaks where the prior pass had no code-reading error; dispatch fresh after section or page rewrites.
   - **Subjective English judges** (default **1 pass**, hard cap **1 fresh auto re-run**, circuit-break to Stop 2 if Round 2 still fails):
     - Owner-authored prose, isolated 1–2 sentence tweaks, or declined suggestions trigger **0 re-runs** unless the owner asks.
     - Trigger **1 fresh `editor-test`** in two cases: after an agent-authored substantial rewrite (pre-Stop-2 recovery from `Needs rewrite` / `Needs heavy edits`, or a post-Stop-2 delegated multi-paragraph/`structure` reshape, with `{CHANGED}` narrowed to the rewritten unit), or before English freeze when multiple fact-check patches have accumulated across separate paragraphs or table rows of a page since its last editor test (whole-page or whole-section read, because piecemeal code-driven patches quietly inject spec phrasing even when each looked fine alone). Show the owner the diff before freeze if post-walk.
     - `dify-docs-reader-test` runs **1 pass only**, re-running (1 fresh pass) solely after a whole-page `Needs rewrite` that changed task sequence or overall framing.
4. **Freeze English** with the owner before translating.

## Translate and check (S6–S7)

Read now: `tools/translate/formatting-zh.md`, `tools/translate/formatting-ja.md`, and the glossary.

Every English change ships `zh/` and `ja/` in the same PR, with new pages registered in all three `docs.json` navigation trees.

1. **Translate from the frozen English files on disk** (in parallel for `zh/` and `ja/`). For a `use-dify` page whose sibling audience copy (`cloud` ↔ `self-host`) already has a matching English source at the same release, copy and adapt its translation (links, disclaimer backlink, audience-specific blocks) rather than re-translating. Mirror any deletion across both translations.
2. **Run `dify-docs-translation-test`** automatically (one judge per language by default) and act per its step 3: apply `Ship with light edits` marks directly whenever frozen English is unambiguous and glossary terms are settled, retranslate marked sections or pages whole from frozen English with **at most 1 fresh re-judge** (`{CHANGED}` scoped on partial edits) on `Needs heavy edits` or `Needs retranslation`, and stop for the owner only on English ambiguity, unsettled terminology, or repeated re-judge failure.
3. **Run final deterministic checks**:
   - On changed files: `dify-docs-format-check` (including `check-parity.py`), `dify-docs-terminology-check`, and any pack S7 verifiers.
   - At the repository level: in `dify-docs`, run `python3 tools/check-links.py --internal` (no file arguments; must print `Broken links: 0` and `Broken anchors: 0`) and `mint validate` (must print `success build validation passed`); in other repositories, run the repo-level gates named in their `AGENTS.md`.

## Close (S8, Stop 3)

Present the summary, check results, open items (`UNVERIFIED` claims, `ui-finding`s, `product-gap`s, glossary additions, affected sibling copies in Cloud, Self-Host, or Enterprise), and the PR draft for owner confirmation. Record in the PR description which checks ran, at which pinned ref, and what the fact-check covered.
