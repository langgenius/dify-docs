# Chinese Documentation Formatting Guide

Formatting rules specific to Chinese (zh) translations. These supplement the general formatting guide at `writing-guides/formatting-guide.md`.

---

## CJK-Latin Spacing

Always insert a space between Chinese characters and adjacent Latin letters, numbers, or backticked code. The only exception is a literal UI label quoted in bold (see **UI labels** below).

| Correct | Incorrect |
|:--------|:----------|
| 使用 Docker 部署 | 使用Docker部署 |
| 最大文件大小为 15 MB | 最大文件大小为15MB |
| 设置 `Temperature` 参数 | 设置`Temperature`参数 |
| 支持 3 种模型 | 支持3种模型 |

**Exception:** No space between two adjacent punctuation marks. Punctuation includes full-width CJK marks (。、，；：）, backticks, and markdown brackets (`[`, `]`, `(`, `)`).

| Correct | Incorrect |
|:--------|:----------|
| 默认为 `"untitled"`。 | 默认为 `"untitled"` 。 |
| `"page"`、`"database"` | `"page"` 、 `"database"` |
| 详见（[链接](/path)）。 | 详见（ [链接](/path) ）。 |
| 返回。`streaming` 模式 | 返回。 `streaming` 模式 |

**UI labels:** When quoting a UI label in bold, preserve the product's exact spacing inside the label, for example `**管理MCP**`. Do not insert or remove spaces inside a literal label. Surrounding prose still follows this rule, and spaces outside the bold markup follow [Emphasis](#emphasis).

## Punctuation

Use full-width punctuation in Chinese text:

| Type | Full-width | Half-width (do not use) |
|:-----|:-----------|:------------------------|
| Comma | ， | , |
| Period | 。 | . |
| Colon | ： | : |
| Semicolon | ； | ; |
| Question mark | ？ | ? |
| Exclamation | ！ | ! |
| Parentheses | （） | () |

**Exception:** Use half-width punctuation inside code, URLs, and backticked text.

### Enumeration Comma

Use the enumeration comma `、` (not `，`) to separate parallel items within a sentence.

| Correct | Incorrect |
|:--------|:----------|
| 支持 Workflow、Chatflow、Agent | 支持 Workflow，Chatflow，Agent |
| 包括文本、图片、音频 | 包括文本，图片，音频 |

### Ellipsis

Use the Chinese ellipsis `……` (two full-width ellipsis characters, six dots). Never use `...` (three half-width dots).

Do not combine `……` with `等` in the same phrase.

### Slash

Use a half-width slash `/` (not full-width `／`) to express alternatives between two short items. For three or more parallel items, use `、` instead.

| Correct | Incorrect |
|:--------|:----------|
| 开启/关闭 | 开启／关闭 |
| 支持 Workflow、Chatflow、Agent | 支持 Workflow/Chatflow/Agent |

## Quotation Marks

Use corner bracket quotation marks:

- Single: 「  」
- Double (nested): 『  』

## Emphasis

Do not use italic emphasis (`*text*`) in Chinese text. CJK italic rendering is poor in most fonts. Use bold (`**text**`) instead when emphasis is needed.

When bold text is adjacent to Chinese characters, insert a space on each side:

| Correct | Incorrect |
|:--------|:----------|
| 点击 **发布** 使应用可用 | 点击**发布**使应用可用 |
| 前往 **工具** 或 **插件** | 前往**工具**或**插件** |
| 以 **高质量** 模式索引 | 以**高质量**模式索引 |

No space is needed when bold text is adjacent to punctuation or the start of a line.

## Links

When link text is adjacent to Chinese characters, insert a space on each side:

| Correct | Incorrect |
|:--------|:----------|
| 详见 [环境变量](/path) 了解更多 | 详见[环境变量](/path)了解更多 |
| 请参考 [API 文档](/path) | 请参考[API 文档](/path) |

No space is needed when link text is adjacent to punctuation.

For cross-links to other documentation pages, change the `/en/` path prefix in the English source to `/zh/`.

Same-page anchors keep CJK characters and full-width punctuation (`：`, `，`) as-is, not stripped or hyphenated: `## 示例：内容审核工作流` → `(#示例：内容审核工作流)`. Latin letters still lowercase and spaces still become hyphens, as in English headings.

### API Reference Cross-Links

In OpenAPI spec descriptions, cross-links carry the language prefix and English slugs — identical to the English URL except the prefix: `/zh/api-reference/{en-tag-kebab}/{en-summary-kebab}`. Translate the link text; never translate the URL segments.

| English | Chinese |
|:--------|:--------|
| `[Get Human Input Form](/en/api-reference/human-input/get-human-input-form)` | `[获取人工介入表单](/zh/api-reference/human-input/get-human-input-form)` |

## Numbers

- Use Arabic numerals (1, 2, 3), not Chinese numerals (一、二、三), for
  technical content.
- Use half-width numbers even in Chinese text.
- Use `～` (full-width tilde) for numeric ranges, not hyphens or en dashes.
- No space before `%` or `°`.

| Correct | Incorrect |
|:--------|:----------|
| 第 10～15 页 | 第 10-15 页 |
| 15% | 15 % |

## Headings

Do not end headings with sentence-ending punctuation (`。，、；：`). Paired marks like quotation marks and parentheses are acceptable.

## Lists

- If list items are complete sentences, end each with `。`.
- If list items are short phrases or fragments, omit trailing punctuation.
- Never mix the two styles within a single list.

## Translation Disclaimer

Every translated page must include the translation disclaimer directly below the frontmatter, before any body content:

```mdx
> 本文档由 AI 自动翻译。如有任何不准确之处，请参考 [英文原版](/en/path/to/page)。
```

Keep the disclaimer regardless of whether the page has been human-reviewed. The English source is always the canonical version, and readers benefit from a consistent pointer to it on every translated page.

**Exception:** Pages whose frontmatter sets `mode: "custom"` or `mode: "frame"` (the chrome-less landing pages: `home.mdx`, the two `use-dify/getting-started/introduction.mdx` pages, and `self-host/deploy/overview.mdx`) carry no disclaimer. Do not add one when creating or updating these pages.

## Enterprise Tip Callouts

The paid-feature `<Tip>` pattern (`writing-guides/style-guide.md` § Paid Feature Callouts) has a standard Chinese rendering. Keep "Dify Enterprise" in English, keep the contact-sales URL unchanged, and link the words that name the capability to the Enterprise docs page under `/zh/`:

```mdx
<Tip>
在 Dify Enterprise 中，你可以 [某项能力](https://enterprise-docs.dify.ai/zh/…)…。如需了解更多，请 [联系销售](https://share-na2.hsforms.com/1O3Rajx4URXm88UzneXYpCw40s9fk)。
</Tip>
```

When the Tip also names Dify Cloud, the close covers both products. With paid Cloud plans only: 可查看 [Dify Cloud 价格](https://dify.ai/zh/pricing)，或 [联系销售](https://share-na2.hsforms.com/1O3Rajx4URXm88UzneXYpCw40s9fk) 了解 Dify Enterprise。 When the Sandbox plan includes the capability: 可 [在 Dify Cloud 上免费试用](https://cloud.dify.ai)。

## Who Can Do This? Blocks

The permission block (`writing-guides/style-guide.md` § Permission Requirements) has a standard Chinese rendering. Custom-role lines (Enterprise) use a collapsible `<Accordion>` that exposes the default roles in the title; fixed-role lines (Community Edition and Dify Cloud) and Enterprise Owner-only actions use a matching non-collapsible `<Callout>`:

```mdx
<Accordion icon="user-lock" className="who-can" title="可操作角色：所有者、管理者（或拥有对应权限的成员）">
其他成员需要 `编辑和删除凭据` 权限。
</Accordion>
```

```mdx
<Callout icon="user-lock" className="who-can who-can-static">
可操作角色：所有者、管理员、编辑者
</Callout>
```

| English | Chinese |
|:--------|:--------|
| `Who can do this: Owner, Admins, and Editors` | `可操作角色：所有者、管理员、编辑者` |
| `Who can do this: Owner, Admins, and the Editor who created the app` | `可操作角色：所有者、管理员、创建该应用的编辑者` |
| `Who can do this: Owner only` | `可操作角色：仅所有者` |
| `Who can do this: Owner, Admins (or members with permission)` | `可操作角色：所有者、管理者（或拥有对应权限的成员）` |
| `Who can do this: Owner, Admins, Editors, creator (conditions apply)` | `可操作角色：所有者、管理者、编辑者、创建者（含附加条件）` |
| Anyone else needs `<Permission>`. | 其他成员需要 `<权限>` 权限。 |
| Anyone else needs `<Permission>` on the app. | 其他成员需要对该应用的 `<权限>` 权限。 |
| Anyone else needs `<A>` and `<B>`. | 其他成员需要同时拥有 `<A>` 和 `<B>` 权限。 |
| Anyone else needs all of these permissions: | 其他成员需要同时拥有以下全部权限： |
| Opening a run's details also needs `Create apps`. | 打开运行详情还需要 `创建应用` 权限。 |
| Additional permissions by action: (`Action \| Additional permissions`) | 按操作还需要：（`操作 \| 额外权限`） |
| Permissions vary by action. Anyone else needs the permissions below: (`Action \| Default roles \| Permissions`) | 不同操作所需权限不同，其他成员需要以下权限：（`操作 \| 默认角色 \| 所需权限`） |

Use `可操作角色：` (full-width colon, no trailing space) as the prefix, and full-width parentheses with no leading space for the suffix (`（或拥有对应权限的成员）`, or `（含附加条件）` when sub-actions have different default roles). Role names follow the glossary on Community Edition and Dify Cloud pages (管理员 for Admin) and the Enterprise glossary on Enterprise pages from 3.11.x (管理者). Permission names are the console's Chinese labels in inline code.

UI instructions follow the style guide's § Patterns to Use, **Starting surfaces and UI verbs**. When the English leads with a starting surface, use 「在 <界面> 中，点击 **<项>**。」 (or 「在 <界面> 中，点击 **A** > **B**。」 for a path), with surfaces 在 **<导航标签>** 中, 在应用中, 在知识库中, and 在 **设置** 中 (as in 「在 **集成** 中，点击 **工具插件**。」); when the English leads with a goal, keep natural Chinese clause order. For the verbs, use 点击 for click, 选择 for select, 取消勾选 for clear, 前往 for go to, 开启 and 关闭 for turn on and turn off, and 弹窗 for dialog.

## Translatable Elements

These elements must be translated, not left in English:

- **Component titles and text:** Translate the `title` of `<Tab>`, `<Step>`, `<Accordion>`, and `<Card>`, and the `tip` of `<Tooltip>`. If one contains a UI label, use the official Chinese UI label.
- **Frame captions and image alt text:** Translate both `<Frame caption="...">` and `![alt text]`.
- **Bold UI labels:** When a UI label appears in **bold**, use the official Chinese translation from `web/i18n/locales/zh-Hans/` (`web/i18n/zh-Hans/` on the 1.17.x lines). Refer to the glossary. For labels not in the glossary, resolve the exact i18n key first (see the glossary's UI Labels section), then take the value at that key — never match by value across namespaces.
- **Prompt examples:** Translate natural language text inside code blocks. Keep variable placeholders (`{{variable_name}}`) unchanged.

Configured values the product returns as entered, such as a moderation preset reply, stay in English: they're settings the reader enters, not text the page narrates.

## App-Type Names: Workflow and Chatflow

The **Workflow** and **Chatflow** app types stay in English, like Agent. Add 应用 when naming the app (「Workflow 应用」「Chatflow 应用」). Use 工作流 only for the lowercase collective sense: the workflow engine, workflow-backed runs, workflow nodes, and endpoints shared across app types. Never write 工作流 for the Workflow app type, or 对话流 for Chatflow. Exception: a bold quote of the type-selector UI label mirrors the product UI string (the zh UI labels the Workflow type 工作流), e.g. 选择 **工作流**.

## Cross-Reference Anchors

A heading or tab that carries an explicit stable anchor (`{#stable-id}`, a Tab `id` attribute, or an `<a id>` element — see the formatting guide § Stable Anchors) keeps the same English ID in every language. Link to it with that ID, never a translated slug, and never remove the ID when translating.

For headings without an explicit ID, the link's `#slug` must match the **translated** text, not the English original. Mintlify generates slugs from the source text, so an untranslated anchor will break the link. This applies to both heading anchors and Tab title anchors (`<Tab title="...">` values).

| English source | Chinese translation |
|:---------------|:--------------------|
| `external-knowledge-api#response` | `external-knowledge-api#响应` |
| `setting-indexing-methods#setting-the-retrieval-setting` | `setting-indexing-methods#指定检索设置` |

## Em Dashes

Avoid using `——` in Chinese text. Restructure instead:

| Instead of | Use |
|:-----------|:----|
| A——B——C | A，即 B，C（parenthetical alternative） |
| 如数据库、文件系统——使其可访问 | 如数据库、文件系统，使其可访问 |

## Translation Quality

### Translate Meaning, Not Structure

The single most important rule: after understanding what an English sentence says, write the Chinese from scratch as if you were writing it natively. Do not preserve English clause order, modifier chains, or connector words just because they appear in the source. Fidelity to natural Chinese always outranks fidelity to English structure.

Three macro principles guide this:

1. **Voice it, don't transcribe it.** Internalize the meaning of the source sentence, then write the Chinese as if explaining the concept to a colleague, not as if translating each clause. Looking back at the source pulls you toward its structure; looking away frees you to write natural Chinese.

2. **Trust short verbal clauses over long noun phrases.** Chinese reads more naturally as sequences of short actions than as stacked noun phrases. When you find yourself building chains of `的` or piling up nominal connectors (`X 的 Y 的形式`, `Z 的回退`), restructure into shorter sentences with concrete verbs.

3. **Match register to the document's audience.** Documentation Chinese is professional-conversational, not formal-literary. When a colloquial-natural word and a formal-translated word convey the same meaning, choose the colloquial one. You're writing instructions for engineers, not legal text.

Before finalizing any sentence, read it aloud (silently, in your head). If it wouldn't pass as a native Chinese explanation spoken to a colleague, restructure.

### Patterns to Eliminate

These constructions immediately mark output as machine-translated. Eliminate them whenever possible:

| English source | Translationese (avoid) | Natural Chinese |
|:---------------|:-----------------------|:----------------|
| If your team maintains its own RAG system, you can connect... | 如果你的团队维护着自己的 RAG 系统，你可以将... | 团队自建 RAG 系统时，可将... |
| This lets your AI applications retrieve information directly | 这让你的 AI 应用能够直接检索信息 | AI 应用即可直接检索信息 |
| You can connect these external sources to Dify | 你可以将这些外部知识源连接到 Dify | 可将这些外部知识源连接到 Dify |
| The API service you registered | 你已注册的 API 服务 | 已注册的 API 服务 |

Specific words to drop or shorten when context allows:

- **Drop redundant 「你的」 only when ownership is unambiguously clear and the sentence subject doesn't shift.** Keep 「你/你的」 when: the subject of the current clause differs from the previous one; without it the referent could be misread; or the sentence describes an action the reader performs. Over-dropping creates ambiguity—when in doubt, keep it.
- **Replace 「能够」 with 「能」 or just the verb.** 「让...可以」 chains should be restructured with 「即可」 or rewritten.
- **Default to 「可」 over 「可以」.** Use `可以` only when `可` causes ambiguity or sounds unnatural.

| Instead of | Use |
|:-----------|:----|
| 多个知识库可以共享同一个 API | 多个知识库可共享同一个 API |
| 你可以参考其源代码 | 你可参考其源代码 |
| 你可以选择在 JSON 中返回 | 你可选择在 JSON 中返回 |

### Other Quality Issues

- **Passive voice retention:** Prefer active voice. Write `已启用该功能` instead of `该功能已被启用`.
- **Translationese (翻译腔):** Avoid overuse of `的`, `被`, `和`, and long modifier chains before nouns. Break into shorter clauses.
- **Half-width punctuation leakage:** Ensure all Chinese punctuation is full-width; do not carry over half-width commas or periods from the English source.
- **Avoid `请` in refer-to phrases.** Write `参见 X` or `参考 X`, not `请参见 X` or `请参考 X`. Documentation voice is direct; `请` adds unnecessary deference and does not map from the English source.

### Standard Phrase Translations

| English | Chinese |
|:--------|:--------|
| See xx for details / for more information | 详见 xx |

- In callouts describing an optional path, prefer 可 over 请 (请安装 → 可直接安装).
- Place 仅 and similar modifiers next to what they modify (Dify 对外部知识库仅拥有检索权限), and keep a disambiguating qualifier (外部知识库) even when context seems to make it obvious.
- Prose around a UI element reuses the element's own noun (button 使用教育优惠 → prose 教育优惠, not 教育折扣); keep 将 where it carries sequence.

## Machine-Translation Tells

Chinese that reads as translated from English loses the reader's trust before the content does. Watch for these and rewrite them as a native writer would:

- Essay scaffolding carried over from English connectives (换言之、值得注意的是、综上所述、不仅…而且): cut them, because Chinese prose moves without announcing its moves.
- Rigid 不是…而是… stacks used to contrast every pair of ideas. One is fine; a series reads as a template.
- Nominalized abstractions (单位生产时间、结构性超出) in place of a plain verb: say what happens, with a concrete verb.
- 破折号 (——) as sentence punctuation. Use a full-width comma, colon, or parentheses. Number and date ranges take 「～」, as [Numbers](#numbers) says.
- Sentence after sentence in the same parallel shape. Vary the rhythm.

Full-width punctuation between Chinese clauses (，。：；！？（）「」) is covered under Punctuation above.
