# Documentation Task Guide

## Which Skill to Use

| Task | Skill |
|:-----|:------|
| Write or revise any documentation — guides, API specs, env vars, CLI pages, or anything else | dify-docs-write — loads the writing guides and the doc-type rule pack, then runs the stages from research to check |
| Document a feature that has not shipped yet | dify-docs-new-feature — runs dify-docs-write with the pre-release additions: source intake, parallel research lanes reconciled into one set of findings, and re-verification on a test build |
| Prepare doc updates for a Dify release | Maintainers run the release-sync skill from the team's private registry; it diffs the codebase between two pinned version refs and hands execution to dify-docs-write |

Everything else (research, rule packs, checks) is loaded by these three — start here, not there.

## Post-Writing Verification

Once the English draft is reviewed (after the drafter's own read-back per `dify-docs-write`), run Steps 1–3 on the English page before translating to `zh/` and `ja/`, then run Step 4 and re-run Steps 2–3 on the translations. Apply fixes before presenting the work, whether or not the edit entered through `dify-docs-write`. Each, except the fact-check, is a self-contained skill.

| Step | Skill | Purpose |
|:-----|:------|:--------|
| 1 | a fact-check, dify-docs-editor-test, dify-docs-reader-test | Run in parallel on the English page as `dify-docs-write` § "Check English (S7, Stop 2)" describes: the fact-check verifies this round's claims against the pinned code, tests, or upstream PR text; the editor test judges mental-model clarity, prose quality, and hard style-guide rules; and the reader test catches first-time-reader blockers and blind spots. The main session curates all three into one decision list for the owner before applying fixes. |
| 2 | dify-docs-format-check | Enforce formatting rules on changed files, routed by path: `formatting-guide.md` for `en/`, general + Chinese/Japanese-specific rules for `zh/` and `ja/`; also checks permission statements and UI terms against the style guide. |
| 3 | dify-docs-terminology-check | Verify terminology consistency against the glossary and codebase UI labels, in prose and in the UI strings shown in screenshots. |
| 4 | dify-docs-translation-test | On the zh and ja pages, once they are translated from the final English: a fresh agent judges each beside its English source against the language's formatting guide and the glossary, with the same form of marks and verdict; the API pack's specs use its parity check instead. |

Steps 2 and 3 audit the whole document, not just the diff, and run on the English before translation and on zh and ja after step 4. Step 2 also checks that the zh and ja pages carry the same sections and blocks as the English page, which passes only once the translations are in.

## Syncing the Dify codebase safely

Skills that verify behavior against the dify or graphon codebase read files at a pinned ref instead of switching branches. The clone may hold a feature branch or uncommitted work — never run `git checkout` or `git pull` in a tree you have not confirmed is clean.

The backend is split across two repos. Built-in workflow nodes, the graph engine, the runtime, and `model_runtime` live in `graphon`, version-pinned in `dify/api/pyproject.toml`; integration nodes (Agent, Knowledge, Datasource, Trigger), orchestration, RAG, and tools stay in `dify`. Verify against the graphon version dify pins, never graphon `main`. Code on a development branch may be in flux: when behavior is ambiguous there, ask rather than assume.

1. In the codebase clone, fetch and pin the ref:

   ```bash
   git fetch --tags origin
   REF=$(git rev-parse origin/main)  # or the tag / dev branch the user names
   ```

2. Read files at the pinned ref with `git show`. Build the revspec in its own variable, with braces around the ref — in zsh (the macOS default shell), an unbraced `$REF:<path>` — inline or in an assignment — triggers csh-style modifier expansion (`:a` means absolute-path, so `$REF:api/…` expands to `<cwd><ref>pi/…`), handing git a mangled argument while a piped command still exits 0 with empty output. Other shells mangle differently; the braced form is safe everywhere:

   ```bash
   REVSPEC="${REF}:api/pyproject.toml"
   git show "$REVSPEC"
   ```

   Never read an empty result as "unchanged" or "file absent". If the output is empty, confirm the path exists at the ref (`git ls-tree "$REF" -- <path>`) before concluding anything.

3. If the task truly needs a full checkout (e.g., running a script over the whole tree), use a detached worktree, which leaves the clone untouched:

   ```bash
   git worktree add --detach ../dify-verify "$REF"
   # work in ../dify-verify, then:
   git worktree remove ../dify-verify
   ```

Record the SHA you verified against (`$REF`) in your report.

To tell whether an upstream PR has reached a branch, read its merge commit (`gh pr view <n> --repo langgenius/dify --json mergeCommit`) and test that SHA. A backport's message lists the PR's own commits, which a squash merge never puts on `main`.

## Reference Files

- **style-guide.md** — Voice, tone, organizing and presenting content (components, callouts), permission requirements, writing patterns
- **formatting-guide.md** — MDX formatting, Mintlify components, headings, lists, code
- **glossary.md** — Standardized terminology with Chinese and Japanese translations
