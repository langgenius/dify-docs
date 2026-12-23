# Dify Documentation Formatting Guide

This document defines the formatting standards for Dify documentation. Contributors can load this guide into an AI assistant to automatically check and fix formatting issues during the writing process.

> **For AI assistants:** When a contributor asks you to review their documentation, check every rule in this guide and report violations with line-level references. When asked to fix formatting, apply all rules in a single pass.

---

## Frontmatter

Every MDX file must start with YAML frontmatter containing at least `title` and `description`:

```yaml
---
title: Page Title
description: A concise summary of what this page covers
---
```

- `title` is **required**. `description` is required for new pages; an existing page without one gets one over time.
- `description` should not end with a period.
- `sidebarTitle` is optional. Add it when the title is too long for the sidebar, or when other pages in the same group follow a specific `sidebarTitle` convention.
- Leave values unquoted by default. Wrap a value in double quotes only when it contains a colon followed by a space, for example `title: "Step 1: Create Knowledge Pipeline"`. Without the quotes, YAML will misread everything after the colon.
- Leave one blank line after the closing `---` before the document body.

---

## Headings

- Use **title case**: `## Model Selection and Parameters`, not `## Model selection and parameters`.
- Page titles and section titles starting with a verb should use the base form (imperative), not the "-ing" form: `## Create a Workflow`, not `## Creating a Workflow`.
- Use H2 (`##`) for major sections, H3 (`###`) for subsections, H4 (`####`) for deeper subsections.
- Do not skip heading levels (e.g., don't jump from H2 to H4).
- One blank line before and after each heading.
- Do not add a trailing `#` to headings.

---

## Bold and Italic

### Bold (`**text**`)

Use bold for:

- **UI elements**: button names, menu items, tab labels, field names.
  - Example: `Click **Save and Authorize** to confirm.`
- **Key terms** when first introduced or when emphasis is critical.

Permission names are the exception: write them in inline code, such as `Create apps`. A permission is the name of a setting rather than something to click, and inline code keeps it apart from the buttons around it.

Do not use bold for general emphasis in running text. If everything is bold, nothing stands out.

When enumerating the possible values of a column or menu in prose, leave the values unbolded—bold marks the element the reader must find or click, not every string the UI can display.

Do not include trailing punctuation (colons, commas, periods) inside bold markup. Write `**Upload Method**:` not `**Upload Method:**`.

### Italic (`*text*`)

- Always use single asterisks (`*text*`), never underscores (`_text_`).
- Use sparingly — for semantic emphasis, alternative phrasings, or example values.
  - Example: `Both plugin triggers and webhook triggers make your workflow *event-driven*.`

### Quotation Marks

- Do not use double quotation marks for emphasis. Use italics instead.
- Use double quotation marks for direct quotations and for referring to literal words or phrases when backticks are not more appropriate.

---

Use the exact bolded label at the step where the reader has to find the control ("click **Keep golden question**"). Anywhere else, describe what they are doing in plain English ("save the runs that came back right as golden questions") rather than turning the label into a verb.

## Lists

- Use dashes (`-`) for unordered lists, not asterisks (`*`).
- Use numbered lists (`1.`, `2.`, `3.`) only for sequential steps.
- Leave a blank line before the first list item and after the last.
- For descriptive lists, use the **bold label + colon** pattern:

```markdown
- **Delivery method**: How the request form reaches recipients.
- **Form content**: What information recipients will see.
```

- End list items with a period when they are complete sentences or clauses. Omit periods for short phrases or fragments.
- Nested lists: indent with 2 spaces.
- If an expanded description, callout, or image belongs to a specific list item rather than the main body text, indent it with two spaces below that item to ensure correct rendering.

---

## Code

### Inline Code

Use backticks for:

- Variable names: `` `{{variable_name}}` ``
- File paths and extensions: `` `.env` ``, `` `docker-compose.yml` ``
- Configuration values: `` `streaming` ``, `` `true` ``
- Special characters and delimiters: `` `\n\n` ``
- Exact strings a user must type or match: `` `yes` ``, `` `DELETE` ``
- Statuses, column values, and messages the product displays, quoted exactly so the reader can match them on screen: `` `Running` ``, `` `Dataset headers must be unique.` ``

Do not use backticks for product names, the UI elements that take bold (buttons, menu items, tabs, fields), or general English words.

### Code Blocks

- Always specify a language tag: `` ```python ``, `` ```bash ``, `` ```json ``, `` ```text ``.
- Use `` ```text `` for plain text, prompts, or output that isn't code.
- One blank line before and after the code block.
- No indentation inside code blocks (start at column 0).

---

## Links

### Internal Links

- Use absolute paths from the language root: `[Link text](/en/path/to/page)`
- API reference links use the language prefix and English slugs, like other internal links: `[Link text](/en/api-reference/<tag>/<endpoint>)` (zh/ja use `/zh/`, `/ja/` with the same English slugs)
- Include anchor references when linking to a specific section: `[Retrieval Settings](/en/cloud/use-dify/knowledge/create-knowledge/setting-indexing-methods#setting-the-retrieval-setting)`
- Use descriptive link text. Never use "click here" or "here" as link text.

### External Links

- Use full URLs: `[Dify Marketplace](https://marketplace.dify.ai/)`
- Ensure all external links are HTTPS.

### Stable Anchors

Anchors are auto-generated from heading text, so they change when a heading is reworded or translated. A heading or tab that the Dify product UI deep-links to therefore carries an explicit anchor ID, the same English kebab-case ID in all three languages, because the internal link check cannot see links in the product code. A link between documentation pages needs no new ID: it can use the auto-generated anchor, since the link check fails the pull request when a heading change breaks it. An explicit ID already in place stays, and links to that heading use the ID.

| Position | Syntax |
|:---------|:-------|
| Markdown heading at the top level of a page | `## Dify 教育版 {#dify-for-education}` |
| `<Tab>` / `<Accordion>` | `<Tab title="新 Agent" id="new-agent">` |
| Heading inside a JSX component (e.g. within a `<Tab>`) | `<a id="give-it-a-task"></a>` on its own line above the heading — the `{#id}` syntax fails to build there, because braces inside a component parse as JSX expressions |

An explicit ID **replaces** the auto-generated anchor. When adding one to an existing heading, update every link that used the old anchor in the same pass: cross-page links in all three languages and same-page `[text](#anchor)` links. Verify with:

```bash
python3 tools/check-links.py --internal
```

The run must report `Broken anchors: 0`.

---

## Images

For editorial guidance on whether to include an image at all, see the [Style Guide](./style-guide.md#images). The rules below cover mechanics only.

### Syntax

Use a `<Frame>` component wrapping a markdown image. This gives responsive sizing, consistent visual styling, and proper caption support. Do not use bare `<img>` tags.

```mdx
<Frame>
  ![LLM Node Overview](/images/use-dify/workflow/llm-node-overview.png)
</Frame>
```

When a narrow UI screenshot stretches poorly at full column width, wrap an `<img>` tag with an explicit `width` attribute inside `<Frame>`. The alt-text, caption, and filename rules below still apply.

```mdx
<Frame caption="Condition in the IF/ELSE Node">
  <img src="/images/use-dify/workflow/human-input-example-refund-ifelse.png" alt="Condition in the IF/ELSE Node" width="400" />
</Frame>
```

### Alt Text

Every image must have descriptive alt text. Alt text is read by screen readers and shown when an image fails to load.

- Use **Title Case**, matching the convention for headings and UI element references.
- Describe what the image communicates in context, not its visual appearance. "LLM Node Configuration Panel" is better than "Screenshot of a form with dropdowns."
- Keep alt text under 125 characters. Screen readers truncate beyond that length.
- Use `alt=""` (empty) for purely decorative images that carry no information. This is rare in documentation.

### Captions

Captions are visible to every reader; alt text is a fallback for screen readers and broken-image cases. They differ in visibility, but they describe the same image, so they should say the same thing.

- Required when two or more images are presented together for comparison. Each image in the set needs a caption identifying what it shows, so readers can tell the images apart without inferring from context.
- Optional elsewhere.
- Use **Title Case** for captions.
- **When a Frame has a caption, the alt text must match the caption exactly.** If you cannot think of a reason the two should differ, they should be identical.

```mdx
<Frame caption="Correct: Highlight Used for Emphasis">
  ![Correct: Highlight Used for Emphasis](/images/shared/emphasis-highlight.png)
</Frame>

<Frame caption="Incorrect: Bounding Box Used for Emphasis">
  ![Incorrect: Bounding Box Used for Emphasis](/images/shared/emphasis-box.png)
</Frame>
```

### Storage

Every image and video a page shows is a file in this repo under `/images/`, referenced by its path, such as `/images/use-dify/workflow/llm-node-overview.png`. Never embed one from a URL, whether a CDN, an image host, or another site: the page would then depend on a host the docs don't control, and Mintlify optimizes only the images it serves from the repo.

Files are organized by **content domain**, not by where the image is referenced from. A content domain is a stable topical area that outlives nav reshuffles and physical folder refactors.

### Tier 1: top-level dropdown

A stable set of content domains (independent of the current navigation structure), plus `shared/` for cross-section assets:

- `images/use-dify/`
- `images/develop-plugin/`
- `images/self-host/`
- `images/api-reference/`
- `images/shared/`

### Tier 2: content domain

A **closed list** of topical subfolders within each tier-1 section. Contributors choose from this list. Adding a new tier-2 folder requires a writing team discussion; do not create ad-hoc folders.

**`images/use-dify/`**

- `get-started/` — introductions, concepts, onboarding visuals
- `workflow/` — workflow and chatflow authoring, nodes (including agent nodes), debug
- `basic-app/` — agent apps, chatbot apps, completion apps, and other non-workflow app types
- `knowledge/` — knowledge bases, documents, retrieval, indexing
- `monitor/` — monitoring dashboards, logs, analytics
- `publish/` — publishing apps, WebApp chrome, API access, conversation features
- `tutorial/` — step-by-step guides, multi-lesson series
- `workspace/` — team settings, credentials, model providers, billing

**`images/develop-plugin/`**

- `get-started/`
- `dev-guide/` — plugin development walkthroughs
- `specs/` — schemas, manifests, specifications
- `publish/` — marketplace listing and release

**`images/self-host/`** and **`images/api-reference/`**

Flat within the tier-1 folder for now. Tier-2 will be added when content volume justifies it.

### Tier 3: per-tutorial subfolders and rare promotions

Tier-3 subfolders apply in two cases.

**Tutorials always get their own tier-3 subfolder, regardless of image count.** Each tutorial is a self-contained unit, and its images do not mix with images from other tutorials. For multi-lesson series like Workflow 101, each lesson is its own tier-3 subfolder.

- `images/use-dify/tutorial/simple-chatbot/` — single-page tutorial, one folder
- `images/use-dify/tutorial/workflow-101-lesson-01/` — multi-lesson series, one folder per lesson

**Other tier-2 folders may earn a tier-3 promotion** when they accumulate roughly 30 or more images AND the excess is a self-contained sub-area. For smaller sub-areas, use a filename prefix instead of a new folder. For example, `workflow/trigger-schedule-config.png` rather than `workflow/trigger/schedule-config.png` when there are only a handful of trigger images.

Promotions to tier-3 require updating every reference to every image in the affected sub-area, across `en/`, `zh/`, and `ja/`. Use the migration tooling at `tools/image-migration/` if it exists, or script the rename pass to keep references in sync.

### When a folder path provides context, do not repeat it in filenames

When an image lives inside a descriptive subfolder, the filename should not duplicate the folder's context. Inside `images/use-dify/tutorial/workflow-101-lesson-02/`, the file is `start-node.png`, not `workflow-101-lesson-02-start-node.png`. The folder path already says what lesson and series the image belongs to.

This applies most strongly to tier-3 tutorial folders where the folder name encodes the tutorial identity. In tier-2 folders where the subfolder is a broad domain like `workflow/`, filenames may still need a domain-specific prefix for grep-friendliness.

### Naming

Format: `[descriptive-name].[extension]`, optionally with a module prefix and a two-digit sequence suffix.

- **kebab-case, lowercase, ASCII only.** No underscores, spaces, Chinese characters, parentheses, or special characters (`@`, `&`, and so on).
- **Lowercase file extensions.** `.png`, not `.PNG`. `.jpg`, not `.JPG`.
- **No retina suffixes in filenames.** Strip `@2x`, `@3x`, and similar designators. They describe display metadata, not content. The file may still be a 2x asset; the filename does not need to advertise it.
- **Descriptive and specific.** `workflow-llm-node-parameters.png` beats `workflow-01.png` or `screenshot.png`.
- **Base-form verbs.** `configure-load-balance`, not `configuring-load-balance`. Matches the heading convention.
- **Module prefix is optional** when the subfolder already provides scope. Use a prefix when the filename alone would be ambiguous out of context, or when you want grep-friendly grouping within a subfolder.
- **Numeric suffix only for genuine sequences.** Use `01`, `02`, `03` (zero-padded to two digits) only when multiple images share the same module and description and need ordering. Zero-padding ensures natural sort order. Do not use numeric suffixes as a shortcut for lazy naming.

Examples:

- ✅ `images/use-dify/workflow/llm-node-overview.png`
- ✅ `images/use-dify/workflow/llm-configure-parameters-01.png`
- ✅ `images/use-dify/tutorial/workflow-101-lesson-02/start-node.png`
- ✅ `images/develop-plugin/publish/marketplace-submit-form.png`
- ❌ `images/use-dify/workflow/llm_node_overview.png` (underscores)
- ❌ `images/use-dify/workflow/CleanShot2025-07-07at07.28.04@2x.png` (default tool name, retina suffix, special characters)
- ❌ `images/use-dify/workflow/llm-node-overview.PNG` (uppercase extension)
- ❌ `images/use-dify/workflow/screenshot-01.png` (not descriptive)

Rename default tool outputs (`CleanShot*`, `Screenshot*`, `IMG_*`) before committing.

### File Format and Size

- **PNG** for UI screenshots.
- **SVG** for icons, logos, and diagrams.
- **MP4 or WebP** for motion. Avoid GIF for static images; use GIF only when you need autoplay in contexts that do not support video.
- Avoid JPEG for documentation screenshots. JPEG compression artifacts degrade UI detail.
- Capture screenshots at **2x resolution** (Retina) so they render sharply on high-DPI displays.
- Compress before committing (TinyPNG, squoosh, or equivalent). Target under 500 KB per image where feasible. Every file, videos included, must stay under 20 MB, the largest file Mintlify serves.

---

## Mintlify Components

Which component a block needs is decided in the style guide's [Organize and Present the Content](./style-guide.md#organize-and-present-the-content); this section covers how to write each one.

### Callouts

Use these for callouts instead of italics or raw text. Each serves a different purpose:

| Component | When to use |
|:----------|:------------|
| `<Info>` | General informational content—helpful context, version-specific or deployment-specific details |
| `<Tip>` | Helpful suggestions or shortcuts; on Cloud pages, plan availability and the Enterprise pointer (see the style guide's [Paid Feature Callouts](./style-guide.md#paid-feature-callouts)) |
| `<Note>` | Important information that requires attention—missing it could lead to potential complications |
| `<Warning>` | Actions that could cause errors or data loss |
| `<Danger>` | Security risks, such as a URL or key that grants access to whoever holds it |
| `<Check>` | The result that shows a procedure worked, at its end |
| `<Accordion className="who-can">` / `<Callout className="who-can who-can-static">` | A task's role or permission requirement, as a **Who can do this?** block (collapsible on custom-role lines, single-line static on fixed-role lines); markup and wording in the style guide's [Permission Requirements](./style-guide.md#permission-requirements) |

Format:

```mdx
<Info>
Configure at least one model provider in **System Settings** > **Model Providers** before using LLM nodes.
</Info>
```

- Content inside can include bold, links, and other inline formatting.

### Tabs

Format:

```mdx
<Tabs>
  <Tab title="Visual Editor">
    Content for this tab.
  </Tab>
  <Tab title="JSON Schema">
    Content for this tab.
  </Tab>
</Tabs>
```

- Each `<Tab>` must have a `title` attribute.

### Steps

Format:

````mdx
<Steps>
  <Step title="Clone Dify">
    Clone the source code to your local machine.

    ```bash
    git clone https://github.com/langgenius/dify.git
    ```
  </Step>
  <Step title="Start Dify">
    Go to the docker directory and start the containers.
  </Step>
</Steps>
````

### Columns

Prefer native components over raw HTML or styled `<div>`s. Side-by-side images use `<Columns cols={2}>` wrapping one `<Frame caption="…">` per image (alt text per § Alt Text above); it reflows to one column on narrow screens without CSS.

### Accordion

Format:

```mdx
<Accordion title="What is a webhook?">
  A webhook allows one system to automatically send real-time data to another system.
</Accordion>
```

Troubleshooting and FAQ entry sets use `<AccordionGroup>` with one `<Accordion title="<symptom>">` per entry; the body opens with the cause, no bold lead. Titles are translated per language, since they generate anchors.

### CodeGroup

Use for showing multiple code variants of the same operation:

````mdx
<CodeGroup>
  ```bash Docker Compose V2
  docker compose up -d
  ```
  ```bash Docker Compose V1
  docker-compose up -d
  ```
</CodeGroup>
````

---

## Tables

- Left-align columns by default using `:---`.
- Use bold for header row content only when it adds clarity.
- For multi-line content within cells, prefer lists or components. When manual line breaks are needed, use `<br/><br/>` between lines.
- Split long description cells at semantic boundaries (what it does / default behavior / how to change it), one break per boundary — long cells hurt more in a table than an extra break does.
- Mintlify components (`<Info>`, `<Note>`) can be embedded within table cells when necessary.

```markdown
| Setting       | Description                              |
|:--------------|:-----------------------------------------|
| **Name**      | Identifies the knowledge base.           |
| **Description** | Indicates the knowledge base's purpose.|
```

---

## UI Element References

| Element type | Format | Example |
|:-------------|:-------|:--------|
| Buttons | Bold | `**Save and Authorize**` |
| Menu paths | Bold with arrow | `**System Settings** > **Model Providers**` |
| Tab/section names | Bold | `**Quick Settings**` |
| Field names | Bold | `**Temperature**` |
| Status indicators | Inline code | `` `Edited` ``, `` `Healthy` `` |
| Messages the product displays | Inline code, quoted exactly | `` `Dataset headers must be unique.` `` |
| Permission names | Inline code | `` `Edit and delete credentials` `` |

- Use the arrow character `>` (not `→`, `->`, or `=>`) for menu paths.

---

## Spacing

- **One blank line** between paragraphs, before/after headings, before/after code blocks.
- **No double blank lines** anywhere in the file.

---

## Punctuation

- **Em dashes**: No spaces around em dashes. Write `word—word`, not `word — word`.
- **En dashes**: No spaces around en dashes in ranges. Write `2–4`, not `2 – 4`.
- **Choosing marks**: Choose each mark for what the sentence does: a colon announces what follows (a list, an example, the point), a semicolon joins two closely tied clauses that could each stand alone, an em dash sets off an aside or a turn, parentheses hold a side detail, and a period ends the thought. Then look across the page: when one mark keeps recurring, check whether some of those sentences want a different mark or none, and keep every mark that fits. Repeated structure keeps one mark, such as the colon after each bold label in a list.

---

## Escaping Special Characters

- **Dollar signs**: Mintlify's MDX has remark-math enabled, so paired `$` in prose renders as a LaTeX math span. In source markdown, escape literal `$` as `\$`, including inside bold, lists, and Mintlify components. No escape is needed to display `$` inside code blocks or inline code.
  - ✅ Source markdown: `The Yearly plan costs \$590/year, not \$59/month.`
  - ❌ Source markdown: `The Yearly plan costs $590/year, not $59/month.`

---

## Quick Checklist

Before submitting, verify:

- [ ] Frontmatter has both `title` and `description`
- [ ] Headings use title case; verb-leading titles use imperative form
- [ ] Headings follow the correct hierarchy (H2 → H3 → H4)
- [ ] Bold is used for UI elements and key terms
- [ ] Italics use `*asterisks*`, not `_underscores_`
- [ ] Lists use dashes (`-`), not asterisks (`*`)
- [ ] Code blocks have language tags
- [ ] Internal links use absolute paths (`/en/...`)
- [ ] Headings the product UI deep-links to carry stable anchor IDs; links to a heading with an ID use the ID
- [ ] Images use `<Frame>` wrapping markdown `![]()` (or `<img width="..." />` inside `<Frame>` when a narrow screenshot needs its width constrained); alt text is in title case and under 125 characters
- [ ] Images and videos are repo files under the correct `images/<section>/` subfolder, never embedded from a URL
- [ ] Image filenames use kebab-case, are descriptive, and contain no default tool names
- [ ] Comparison images (two or more shown together) each have a caption
- [ ] No double blank lines
- [ ] Em dashes and en dashes have no surrounding spaces
- [ ] Each punctuation mark fits its sentence, and no mark recurs where another would fit better
- [ ] Dollar signs in prose are escaped as `\$` (not needed inside code)
