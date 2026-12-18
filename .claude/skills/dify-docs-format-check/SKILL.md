---
name: dify-docs-format-check
description: >
  Check formatting compliance in changed documentation against
  writing-guides/formatting-guide.md and tools/translate/formatting-{zh,ja}.md,
  and permission statements and first steps against the style guide's
  Permission Requirements and location-first rules.
  Routes by path: en/ files get the English linter and rules; zh/ and ja/
  files get the CJK linter and rules. Use after finalizing a draft or a
  translation batch, or when the user says "check formatting", "format
  check", "format audit", or "check CJK formatting".
---

# Formatting Check (en / zh / ja)

Read-only audit of documentation formatting. Mechanical rules are enforced by linter scripts in this skill directory; judgment-call rules are checked by reading each file. `check-statements.py` runs on every path in scope, with rules from the style guide rather than the formatting guide. Route the formatting linters by path:

| Files under | Linter | Judgment digest |
|:------------|:-------|:----------------|
| `en/` | `check-format-en.py` | Step 4 (English) |
| `zh/` | `check-format-cjk.py` | Step 5 (CJK shared + Chinese) |
| `ja/` | `check-format-cjk.py` | Step 5 (CJK shared + Japanese) |

## Procedure

1. **Read the rule sources** for the languages in scope. The digests in steps 4-5 are summaries of these files; wherever a digest and its source disagree, the source file wins.
   - `writing-guides/formatting-guide.md` — all languages
   - `tools/translate/formatting-zh.md` — when any `zh/` file is in scope
   - `tools/translate/formatting-ja.md` — when any `ja/` file is in scope
   - `writing-guides/style-guide.md` § Permission Requirements and § Patterns to Use, **Location-first instructions** — for the findings of `check-statements.py`

2. **Detect the files to audit.** Audit entire files, not just diffs. Default to the files currently under review:

   ```bash
   git diff --name-only; git diff --cached --name-only; git status --porcelain | grep '^??'
   ```

   Keep `.mdx`/`.md` files under `en/`, `zh/`, or `ja/`. If none are detected, ask the user which files to check. Translations ship as a zh/ja pair from one English source, so when both changed, audit both in the same session.

3. **Run the linter for each path group and paste its output verbatim** into your report:

   ```bash
   python3 .claude/skills/dify-docs-format-check/check-format-en.py <en files...>
   python3 .claude/skills/dify-docs-format-check/check-format-cjk.py <zh and ja files...>
   ```

   Success signal: each run prints one block per file and ends with `Total violations: {n}`; exit code is 0 when n = 0, 1 otherwise. A file passed to the wrong script is skipped with a stderr note (`skip (non-en)` / `skip (non-zh/ja)`); `check-format-cjk.py` selects the zh or ja rule set from the file path.

   Then check permission statements and first steps, passing every page in scope whatever its language, Enterprise pages included by their paths in that repository:

   ```bash
   python3 .claude/skills/dify-docs-format-check/check-statements.py <changed pages...>
   ```

   Success signal: the run ends with `Total errors: {n}, warnings: {m}`; exit code is 0 when n = 0. Errors are "Who can do this?" blocks that break the style guide's Permission Requirements (`WC-markup`, `WC-label`, `WC-icon`, `WC-shape`); report them as findings to fix before the page ships. Warnings are permission requirements still in an old form (`WC-convert`), terms such as "navigate to" (`T-term`), and first steps that don't start from their surface (`ST-first-step`). A warning on text this round wrote or rewrote is this round's to fix; warnings elsewhere are the page's standing debt: report them with the other pre-existing findings. When a flagged statement belongs outside a block by the style guide's rules, such as a troubleshooting entry, propose `{/* statements: ignore */}` on the line above it in your report rather than adding it. Enterprise folders before 3.13.x are skipped. With `--summary`, the run also lists pages whose permission statements are flagged in some languages but not their twins, which usually means a translation kept an old form the others dropped, or the reverse.

   Then check that the three languages carry the same structure, passing every page in scope whatever its language (a zh or ja path is checked through its English twin):

   ```bash
   python3 tools/check-parity.py --base origin/main <changed pages...>
   ```

   Success signal: `PARITY OK: {n} pages`; otherwise one line per new mismatch and `PARITY ISSUES: {n}`, exit 1. The check compares each English page with its twins by path: heading count and level, then per section the paragraphs, list items, code blocks, table rows, the sequence of components, and anchor ids. Heading text is not compared, and the translation disclaimer is skipped. Mismatches already present at the base ref are listed under `pre-existing` and do not fail the run, because much of the corpus predates this check; report them to the owner with the other pre-existing findings. Skip this check on English still awaiting translation: every mismatch it would report there is one the translation clears.

   Then check that Mintlify can build the site, which neither linter does: an unclosed component, a stray `{` or `<`, or broken frontmatter fails the build. From the repository root:

   ```bash
   mint validate
   ```

   Success signal: `success build validation passed`, exit 0. Anything else exits 1. Most problems print one `warning -` line each, then `Build validation failed`: broken MDX reads `parsing error ./<path>:<line>:<column> - <message>`, and a navigation entry without its file names the page. It builds the whole site, so it runs once per pass, not per file. If `mint` isn't found, install the version CI runs: `npm i -g mint@4.2.917`. An `ENOENT` error naming a file under `src/_props/` is not a docs problem: every run on a machine builds in one shared directory, so two runs at the same time collide. Run it again.

   The scripts are the authoritative deterministic rule list. Violation lines print as `line [rule-id] message` (`check-statements.py` adds the severity: `line [rule] severity: message`) and the messages are self-describing, so do not re-summarize each rule. Rule-ID families: `F-` frontmatter, `H-` headings, `B-` bold/italic, `L-` lists, `C-` code, `Li-` links, `I-` images, `M-` Mintlify components, `U-` UI element references (en only), `S-` spacing, `P-` punctuation, `CJK-` both CJK languages, `ZH-` Chinese only, `JA-` Japanese only. From `check-statements.py`: `WC-` permission statements, `T-` terms and `ST-` first steps (en only).

   Six IDs need context the message alone does not give:

   - `H-ing-verb` (en): section-name gerunds (`Troubleshooting`, `Logging`, `Getting Started`, etc.) are exempt via the `SKIP_ING_HEADINGS` constant in `check-format-en.py`. If a flagged heading is a legitimate section concept, propose the addition to `SKIP_ING_HEADINGS` in your report — do not edit the script.
   - `I-alt-empty` (en): flags every empty alt as a prompt to confirm the image is genuinely decorative, not as a hard error.
   - `Li-envvar-no-reference` (en): comes from the user-guide rule pack (`dify-docs-guides` § Environment Variables in User Guides, rule 5), not the formatting guide, and runs only on `en/self-host/use-dify/` pages. It flags a paragraph, list, table, or callout that names a variable from the Environment Variables reference and has no link to the reference; rule 5 says what form the link takes. Flags on text this round didn't touch are the page's standing debt: report them with the other pre-existing findings.
   - `CJK-disclaimer-missing`: the script looks for the translation disclaimer only within the ~10 lines below the frontmatter, so a disclaimer placed lower in the file still trips it. Pages whose frontmatter sets `mode: "custom"` or `mode: "frame"` are exempt — chrome-less landing pages carry no disclaimer (see the formatting guides' Translation Disclaimer exception).
   - `CJK-cross-lang-link`: `/en/...` links are flagged everywhere except on the disclaimer line, which is allowed to point at the English source.
   - `CJK-latin-spacing`: on lines with an even number of `**` markers, the script skips every complete bold span, not only UI labels. Manually check each bold span with CJK and Latin/digit adjacency: a literal UI label preserves the product's spacing; emphasized prose needs the normal space. Lines with an odd number of `**` markers remain fully checked after code and URLs are stripped. Non-bold quoted labels are not exempt.

   When changing the CJK checker, run `python3 .claude/skills/dify-docs-format-check/test_check_format_cjk.py`. The regression suite must end with `OK` and exit 0. When changing the English checker, run `python3 .claude/skills/dify-docs-format-check/test_check_format_en.py`. The regression suite must end with `OK` and exit 0. When changing the statements checker, run `python3 .claude/skills/dify-docs-format-check/test_check_statements.py`, which must end the same way.

4. **Judgment review — `en/` files.** Digest of `writing-guides/formatting-guide.md` (section names in parentheses; the guide wins on conflict). Read each file and check:

   - **Headings** (§Headings): proper title case — major words capitalized, minor words (`a`, `and`, `the`, `of`, `in`, `on`, `to`, etc.) lowercase except at the start. Flag sentence case, all-lowercase, or inconsistency.
   - **Bold and emphasis** (§Bold and Italic, §Quotation Marks): bold only for UI elements, menu paths, tab/field names, and first-use key terms; permission names are inline code; running-text emphasis is italic or restructured. Flag `"word"` used emphatically rather than as a quotation or literal-phrase reference.
   - **Lists** (§Lists): numbered lists only for sequential steps, otherwise dashes; labeled-concept items use `- **Label**: description.`; items are all sentences (period) or all fragments (no period), never mixed; child content (description, callout, image) indented two spaces under its item.
   - **Links** (§Links): descriptive link text — flag vague text (`this page`, `here`) even when it isn't `click here` exactly.
   - **Images** (§Images: Alt Text, Captions, Storage, Naming): alt text in title case describing what the image communicates ("LLM Node Configuration Panel", not "Screenshot of a form"); comparison images shown together each need a caption (the linter cannot detect adjacency); `alt=""` only for genuinely decorative images; storage path follows the `/images/<tier-1>/<tier-2>/...` taxonomy; filenames descriptive and specific (`workflow-llm-node-parameters.png`, not `screenshot.png`).
   - **Punctuation** (§Punctuation): each mark fits its sentence, and no mark recurs where another would fit better; em and en dashes have no spaces around them.
   - **Tables** (§Tables): left-aligned with `:---`; bold in header row only when it aids clarity; multi-line cells prefer lists or components, falling back to `<br/>` only when a manual break is unavoidable.
   - **Mintlify components** (§Mintlify Components): content inside `<Info>`, `<Note>`, etc. reads cleanly (bold, links work as expected).

5. **Judgment review — `zh/` and `ja/` files.** Digest of `tools/translate/formatting-zh.md` and `tools/translate/formatting-ja.md` (those files win on conflict). The two findings the linter misses most often are **translated anchor slugs** and **`{{placeholder}}` variables left unchanged** in otherwise-translated prompts. Read each file and check:

   - **Translatable elements** (§Translatable Elements, both files): Tab titles (`<Tab title="...">`), Frame captions, and image alt text translated; bold UI labels translated; natural-language prompt examples inside code blocks translated with variable placeholders (`{{variable_name}}`) left unchanged; configured values the product returns as entered, such as a moderation preset reply, stay in English.
   - **Anchors** (§Cross-Reference Anchors, both files): `[text](#anchor)` and `[text](/path#anchor)` use the translated heading slug — the heading `## 响应` produces `#响应`, not `#response`. Exception: a target heading or tab carrying an explicit stable ID (`{#stable-id}`, Tab `id`, or `<a id>`) is linked by that English ID in every language — check the target before flagging an English anchor.
   - **Chinese style** (`formatting-zh.md`): enumeration comma `、` for parallel items within a sentence (§Enumeration Comma); ellipsis `……` used correctly and not combined with `等` in one phrase (§Ellipsis); Arabic numerals for technical content (`3 种`, not `三种`) with idiomatic expressions as the judgment call (§Numbers); translationese — redundant `你的`, unnecessary `会`, `当...时` wrappers, `能够` for `能`, `可以` where `可` suffices (§Translation Quality → Patterns to Eliminate).
   - **Japanese style** (`formatting-ja.md`): `です/ます` maintained in body text (§Writing Style, §Honorifics); headings are noun phrases, not sentences (§Headings); short loanwords (3 morae or fewer) keep the trailing `ー`, longer ones drop it, and established compounds (ワークフロー, ナレッジベース) match the glossary (§Katakana Conventions); middle dot `・` only where readability needs it, none inside established compounds (§Middle Dot); translationese — redundant `あなたの`, `〜することができます` for `〜できます`, `〜とき/〜場合` wrappers, stacked `の` (§Translation Quality → Patterns to Eliminate).

6. **Report.** A judgment finding cites a formatting-guide rule or a difference a reader of the rendered page would see; source-only variation that no rule covers is left out. Paste the raw linter output and the `mint validate` result lines first, then append judgment findings per file:

   ```
   [linter output, verbatim — per file: "### {path}" (the cjk script adds
   " ({lang})"), then "line [rule-id] message" lines or "✅ no deterministic
   issues found", each run ending with "Total violations: {n}"; the
   statements checker lists only files with findings and ends with
   "Total errors: {n}, warnings: {m}"]

   ### Judgment findings

   **{path}**
   - Line {n}: {description of issue} ({rule area})
   ```

   The scripts report only violations; do not invent per-rule "clean" lines they never printed. A file with no violations and no judgment findings needs nothing beyond its `✅ no deterministic issues found` line.

## Important

- Do NOT modify any files. This is a read-only audit: report findings, including any proposed `SKIP_ING_HEADINGS` additions, for the user to review and apply.
- When a flagged item is clearly intentional on inspection (an `-ing` heading that belongs in `SKIP_ING_HEADINGS`, a `_` in a legitimate filename or identifier, a half-width comma inside a Latin acronym, a mainland quotation mark quoted from an external source), surface it but note the ambiguity so the user can decide.
- Glossary and UI-label wording verification is `dify-docs-terminology-check`'s job — do not check terms against the glossary or codebase i18n files here. When a finding overlaps terminology, note it and point the user at that skill.
- The Japanese sentence-length and style-mix checks (`JA-sentence-too-long`, `JA-style-mix`) are heuristic: they flag candidates for human review, not definitive violations.
