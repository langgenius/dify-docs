---
name: dify-cli-docs
description: >
  Rule pack for the CLI & MCP doc set: en/cli/ (the `difyctl` CLI and the MCP
  endpoint) and the Enterprise develop/cli/ trees. Readers, vocabulary, source of truth, rules that protect
  readers, house style, page shape, and content ownership. Loaded by
  dify-docs-write.
---

# Dify CLI & MCP Documentation

Not an entry point: `dify-docs-write` loads this pack for `en/cli/` pages and the Enterprise `develop/cli/` trees.

## Readers

This file governs `en/cli/`, which documents `difyctl` from Dify 1.18.0 on and the MCP endpoint from Dify 1.21.0 on, and any Enterprise version folder whose release is built on Dify 1.18.0 or later, even while its pages are still the older ones copied from the previous folder. MCP content enters an Enterprise folder only once its release is built on Dify 1.21.0 or later. An Enterprise version folder whose release is built on an earlier Dify version follows `references/v1.md` instead, Readers included.

The reader works with Dify apps from a terminal and hands the same work to a coding agent, a script, or a CI job. A second reader skips the terminal: they connect a coding agent to their Dify server over MCP and never install `difyctl`, so the MCP page has to be complete for them without the CLI pages. Others arrive without handing anything over: someone upgrading scripts from the CLI before Dify 1.18.0, an admin who keeps a team's builds in step with the server, and someone deciding whether `difyctl` fits. They know their shell and tools like kubectl and gh, so never explain shell basics. They know Studio and the console, including who can do what and where settings live, so a page names a console setting and moves on rather than walking through it. The docs are for these people: a coding agent learns the CLI from the `difyctl` skill and `help`, so a page where the agent does the work gives the person a simple mental model and only what changes their actions, and leaves whatever the agent asks or shows in the moment to the agent. Code that calls a single app belongs to the Service API, not to these pages. SSO sign-in (`dfoe_` tokens) is Enterprise-only and is documented only in the Enterprise trees.

## Vocabulary

- "server" is both the connection target (`--server`, `DIFY_SERVER`) and the backend acting ("the server returns"). "host" keeps only its network sense (a proxy's `NO_PROXY` list) and appears otherwise only inside quoted CLI messages.
- Name the assistant "coding agent" and the CLI's skill "the `difyctl` skill" at first mention in a section, because Dify has an Agent app type and workspace skills. After that, "your agent" reads clearly, and "skill" on its own means a workspace skill.
- App types as the product names them: Workflow, Chatflow, Chatbot, Text Generator, and legacy Agent, cased as the glossary's Legacy Agent row says. Mode names such as `advanced_chat` appear only in command words, the `<mode>` placeholder, and the Run Apps mode table.
- Builds are named by Dify release ("the 1.18.0 build"), never by a CLI version.
- MCP means four things on Dify's pages: this set's endpoint, which a coding agent connects to "over MCP"; an app published as an MCP server; MCP Connector, which connects a coding agent to an agent knowledge base on Dify Cloud; and an external MCP server added as a tool (`mcp_provider`). Name the one you mean, and spell out Model Context Protocol (MCP) at a page's first mention.

## Source of truth (S2)

Business commands come from the server, not from `cli/`. Each route in `api/controllers/openapi/*.py` declares an `@endpoint` with its op id, summary, effect, requirements, and the Pydantic models that become its flags, and `_catalog.py` serves them as the catalog `difyctl` turns into commands. So an op's flags, requirements, and refusals are verified in `api/controllers/openapi/`, with `auth/requirements.py` for who may call it, and `difyctl help <command>` against a server at the same release prints the same descriptor. The MCP endpoint serves the same catalog: `api/controllers/openapi/mcp.py` takes the calls, `_mcp_tools.py` defines the five tools and which ops an MCP caller sees (an op declared with `mcp=False` is hidden), and `_mcp_call.py` runs each call through the op's own route, so its guards and errors are the ones its `@endpoint` declares. `cli/` holds the rest:

- local commands (`login`, `logout`, `use workspace`, `install skills`, config, cache, `version`): `cli/src/commands/`; `help`: `cli/src/plugins/commands/`
- environment variables: the `DIFY_*` set in `cli/src/plugins/env/index.ts`; the others where they're read, such as `cli/src/net/proxy.ts`, `cli/src/sys/io/color.ts`, `cli/src/sys/index.ts`, and `cli/src/store/manager.ts`; installer variables: `cli/scripts/install-cli.sh` and `cli/scripts/install.ps1`
- error codes and their exit codes: `cli/src/errors/codes.ts`; message strings: at each throw site
- tests that pin strings and behavior: the colocated `*.test.ts` files and the mock server in `cli/test/fixtures/dify-mock/`

Read everything at the Dify release the pages describe (its tag), or at the branch the user names for work ahead of a release, per `writing-guides/index.md` § "Syncing the Dify codebase safely", and record that SHA. `cli/README.md` drifts from what shipped, so it is not a source. The `difyctl` skill (`skills/difyctl/`) ships inside the build, so a page agrees with it or says nothing on that point; where the skill is wrong for the release, the page states what the code does and the gap goes to the user. A claim you cannot verify is left out or marked `{/* VERIFY: … */}`, never softened into a fact. For project context (known bugs, what is shipped versus planned), ask the user.

A command's personal access token scope is the `pat_policy` on its `@endpoint` (values in `api/constants/personal_access_token.py`, enforced in `api/controllers/openapi/auth/personal_access.py`). Use an Access Token lists every server command under the scope that admits it, so a release that adds a command or changes its policy updates that page too.

## Live tests (S2)

A test that runs `difyctl` against a real server is isolated from its first command, `version` and `help` included: run every call as `env -i PATH=/usr/bin:/bin HOME=<scratch>/home DIFY_CONFIG_DIR=<scratch>/cfg <full path to difyctl> …`, sign in only with `login --no-keyring`, and report any call made outside that. The fake home keeps the run out of the tester's own config, cache, and keychain. Isolation doesn't cover the server side: signing in as an account ends that account's other sign-ins on the machine, so test with an account the tester isn't using, or expect to sign them back in.

## Reader tasks (S3)

Run the pipeline's S3 pre-write alignment (`task-analysis.md`) for each command or concept a change adds or alters. CLI readers arrive with a job rather than a command name: sign in on a server or in a container, run an app from a script, let a coding agent drive the CLI, recover from an exit code. The questions on the way to that job decide what a page says beyond the CLI's own help: what to set up first, how to confirm it worked, what to do when it fails. They go into the S4 alignment brief.

## Content ownership (S3, S7)

Each cross-cutting topic lives on one page. The research summary applies this table to the page: what the page owns, it states in full; anything else it needs, it states in a sentence or two where the reader needs it to act, linking the owner only when the reader gains by going there rather than sending them away for a sentence (per `writing-guides/style-guide.md` § "Organize and Present the Content"). The Upgrade page restates old-to-new facts as migration steps; that is its job, not a second home. Connect Your Coding Agent over MCP is the other exception: its reader doesn't read the CLI pages, so it states in full what that reader needs, such as what an agent can build and run, the limits, the rate limit, and its own errors, even where Build Apps or Results, Errors, and Exit Codes owns the same fact for CLI readers. When one of those facts changes, change both pages.

| Content | Owner |
|---|---|
| Choosing between MCP and the CLI | Overview |
| Connecting a coding agent over MCP; what it can and can't do there; which MCP tools run without asking; errors over MCP | Connect Your Coding Agent over MCP |
| Where `difyctl` installs from; the first sign-in, `--insecure`, and its approval checks; the two server switches; the version rule (the latest build works with servers on Dify 1.18.0 or later) | Get Started |
| Setting up a coding agent and the `difyctl` skill | Get Started § Set Up Your Coding Agent |
| Which app types run, and how each one runs | Run Apps § Find Your Apps |
| Human Input pause and resume | Run Apps § Answer a Human Input Form |
| What an update import does; DSL files versus app packages | Create and Update Apps from DSL Files |
| How a job signs in: a personal access token, a workspace access token, or a sign-in token, compared; which account creates a personal access token for a job the team depends on; and passing each through `DIFY_TOKEN` | Use `difyctl` in CI and Automation § Sign In |
| Access tokens in `difyctl` and over MCP: where each client takes the token, the commands each token runs (for a personal access token, by scope), and token errors on both paths, whichever token | Use an Access Token |
| Choosing between a personal access token and a workspace access token, whatever the client | Access Tokens, in the self-host user guide |
| What each kind of access token can do, and creating, changing, replacing, and deleting one | Access Tokens § each kind's tab, in the self-host user guide |
| Sign-in lifetime, sessions, signing out, where the token lives and the config folder per OS | Manage Your Sign-In |
| Switching workspaces, and what overrides a switch | Manage Your Sign-In § Switch Your Workspace |
| Updating the build with `difyctl upgrade`, going back to an earlier build, the update notice, reinstalling the `difyctl` skill, refreshing the command list | Update or Uninstall |
| `help`, `--help`, effect labels, `--input`; `difyctl` never asks before running a command | Find and Run Commands |
| Every command and what it requires | Command Index |
| Environment and installer variables, settings, and which workspace setting wins; mirrors for `upgrade`; the files `difyctl` keeps | Configuration |
| Where output goes, `--json`, and `--verbose`; run results; error codes, exit codes, retries, rate limits | Results, Errors, and Exit Codes |
| The crossing from the CLI before Dify 1.18.0 | Upgrade Across Dify 1.18.0 |

An error's fix lives in one Troubleshooting table. An error any command can raise goes in Results, Errors, and Exit Codes. An error that only one task or feature raises goes on that task's or feature's page, so a person or a coding agent finds the fix where they're working. An error that is a normal branch of a task, such as `draft_changed` on an update import, is handled in the task itself. Access token errors, whichever token and on either path, go on Use an Access Token; the MCP page also states the ones its readers hit, under the exception above, and owns every other error over MCP.

## Rules that protect readers (S5)

- **Sign-in.** An interactive sign-in is `difyctl login --server <url>` approved by a person in a browser, also when a script starts it with `--no-wait` and finishes it with `--resume`. A job with no person present sets `DIFY_SERVER` and `DIFY_TOKEN`, plus `DIFY_WORKSPACE_ID` when a command needs a workspace; the token is one a person signed in for, a personal access token, or a workspace access token. A workspace access token belongs to the workspace rather than a member and only finds and runs the apps it was created for, so an example that builds, tests, or changes an app never offers it. Examples read the token from the CI system's secrets or the environment, never as a literal, because readers copy auth examples into scripts as they are.
- **IDs in examples.** Runnable examples use UUID-shaped app, workspace, and run IDs, because a non-UUID fails validation and the reader's first attempt errors. Values the reader received, such as a form token, stay concrete.
- **Server addresses.** Examples use `https://dify.example.com`. `https://cloud.dify.ai` is named for Dify Cloud readers only where they enter the address (the sign-in step and its troubleshooting fix), never as the example value; `login` has no default server, so the page tells readers to pass the address they open Dify at.
- **Editions.** One `{lang}/cli/` set serves Dify Cloud and self-hosted servers. A fact true on both is stated neutrally; a fact true only on a self-hosted server, such as a server switch, says "on a self-hosted server". Content only Dify Cloud has, such as switching workspaces and agent knowledge bases, carries `<Badge color="blue">Cloud</Badge>`; content a self-hosted server alone has, such as workspace skills, carries `<Badge color="blue">Self-Hosted</Badge>`. Put the badge on the heading of a section about such content, or on a table row or list item of its own; a mention in running prose carries none, because its link leads to a badged section or a self-hosted page. A feature Dify Cloud lacks only because it picks up each release later is not an edition difference: mark it with the release that brought it, such as `<Badge color="blue" size="sm">X.Y.Z</Badge>`, never with a Self-Hosted badge. A page whose whole subject arrived in such a release carries it in its frontmatter instead, such as `tag: 1.21.0`. Both come off in the Cloud release that brings Cloud to that version, through its `cloud/<version>` branch, because from then on they mark no difference. On Use an Access Token, a release badge marks when an operation became available to tokens, which can be later than the release that brought the command. A badge on a heading keeps the default size; inline it is `size="sm"`. A sentence that already names Dify Cloud carries no badge. A page that only one edition has carries `tag: Self-Hosted` or `tag: Cloud` in its frontmatter, which shows beside its title in the nav, instead of a badge in the body.

## House style (S5)

A section opens with when and why you would do it and front-loads its key limitation, because a reader scanning for their case decides in the first line whether to stay. The conventions this doc set has settled on:

- **Commands.** In a code block, every `difyctl` call starts with `difyctl`, with `#` comments as captions; an environment assignment or `$(…)` around it is fine, and supporting shell commands (installing, setting `PATH`, removing files, `jq`) appear as they are. In prose, write the full command where the sentence tells the reader to type it, usually at a section's first mention ("Run `difyctl get console_app`"), and the bare name when naming it in passing, in tables, and later in the section. The command is the actor in a cross-reference ("Run `difyctl get account session` to see your sessions"). Backtick the typeable token, not the category word.
- **JSON.** Name results by field path (`outputs`, `run_id`, `error.message`), trim samples with `…`, and show checks as `jq -e` expressions. Never "envelope".
- **Precedence.** When a value can come from a flag, a variable, and a saved setting, say which wins so it leaves no doubt: "`--workspace-id` wins over `DIFY_WORKSPACE_ID`". A chained "A overrides B, which overrides C" hides the referent of "which"; a numbered list reads clearest for a longer chain.
- **Volatile lists.** Openers stay general and the table carries the specifics, so a new variable or command changes one row rather than the opener.
- **Shipped reality.** Describe what the release does; a fix in flight appears only when the user confirms it and it is verified before publish. No "See Also" sections. Name a Dify release only where it changes what the reader does, such as the version rule or the 1.18.0 crossing.

## Page shape (S5)

The set has five kinds of page, and a kind doesn't do another kind's job. Read the sibling of the page's kind before writing and match it where the content is alike:

- **Start** (Overview, Get Started): route the reader and end at a first working command.
- **Job** (Run Apps; Create and Update Apps from DSL Files for a `<Steps>` sequence): open with a Tip that the reader can hand the page to their coding agent. H2s are tasks ("Run a Workflow"): one to three sentences, a `bash` block, and a Note only where the reader would hit a trap. Build Apps, where the coding agent does the job, keeps its own shape instead: what the agent can and can't do and what the person does while it works, with prompts in place of commands. Connect Your Coding Agent over MCP follows that shape after its connection steps and ends with its own Troubleshooting.
- **Context** (Use `difyctl` in CI and Automation; Use an Access Token): an H2 per path or decision, why before how. Use `difyctl` in CI and Automation ends with one complete worked example, because its paths add up to a job the reader copies. Use an Access Token has none: its paths end where each client takes the token, and the CI page shows the job.
- **Manage** (Manage Your Sign-In; Update or Uninstall): keep `difyctl` working over time, an H2 per thing the reader maintains.
- **Reference** (Find and Run Commands; Command Index; Configuration; Results, Errors, and Exit Codes): lead each H2 with a table where its content is a set of like items, with columns from the sibling: `| Command | What it does | Requires |`, `| Variable | Description |`, `| Exit code | Means | Error codes |`.

Upgrade Across Dify 1.18.0 stands alone. A page that owns a Troubleshooting table ends with `## Troubleshooting` (`| Message | What to do |`). No page carries per-command Arguments or Flags sections: flags come from the server, and `difyctl help <command>` shows them for the reader's own server, so a page names a flag only where its task needs one. Describe failures rather than quoting error strings, except in a Troubleshooting table, where the message is how the reader finds the row.

## Checks (S7)

In each check pass, after the format and terminology checks: `python3 tools/check-links.py --internal` must print `Broken links: 0` and `Broken anchors: 0`. A `<Badge>` in a heading joins the anchor slug (`## Agent Knowledge Bases <Badge color="blue">Cloud</Badge>` is `#agent-knowledge-bases-cloud`) unless the heading carries an explicit `{#id}`. Then confirm against the Content ownership table that no owned topic is re-taught on the changed page; a one- or two-sentence reason the reader needs on the spot stays inline.
