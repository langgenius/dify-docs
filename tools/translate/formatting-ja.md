# Japanese Documentation Formatting Guide

Formatting rules specific to Japanese (ja) translations. These supplement the general formatting guide at `writing-guides/formatting-guide.md`.

Primary references: [JTF Style Guide v3.0](https://www.jtf.jp/tips/styleguide), [Microsoft Japanese Localization Style Guide](https://learn.microsoft.com/en-us/globalization/reference/microsoft-style-guides).

---

## Writing Style

Use **敬体 (です/ます form)** throughout body text. Never mix 敬体 and 常体 within a page.

| Context | Style | Example |
|:--------|:------|:--------|
| Body text | 敬体 (です/ます) | Docker を使用してデプロイします |
| Headings | Noun phrase | プロンプトの作成 |
| Table cells | 常体 or noun phrase | 設定する / 設定 |
| Bullet lists | Consistent within each list | See [Lists](#lists) |

## CJK-Latin Spacing

Always insert a space between Japanese characters and adjacent Latin letters, numbers, or backticked code, as in Chinese. The only exception is a literal UI label quoted in bold (see **UI labels** below).

| Correct | Incorrect |
|:--------|:----------|
| Docker を使用 | Dockerを使用 |
| 最大 15 MB | 最大15MB |
| `Temperature` パラメータ | `Temperature`パラメータ |
| 3 つのノード | 3つのノード |

This rule also applies before Japanese particles (を、は、が、の、に、で、と) when they follow Latin text.

**Exception:** No space between two adjacent punctuation marks. Punctuation includes full-width CJK marks (。、：）, backticks, and markdown brackets (`[`, `]`, `(`, `)`).

| Correct | Incorrect |
|:--------|:----------|
| `"page"`、`"database"` | `"page"` 、 `"database"` |
| 参照（[リンク](/path)）。 | 参照（ [リンク](/path) ）。 |
| です。`streaming` モード | です。 `streaming` モード |

**UI labels:** When quoting a UI label in bold, preserve the product's exact spacing inside the label, for example `**Skillを表示**` or `**API拡張設定を管理**`. Do not insert or remove spaces inside a literal label. Surrounding prose still follows this rule, and spaces outside the bold markup follow [Emphasis](#emphasis).

## Punctuation

Use full-width punctuation in Japanese text:

| Type | Full-width | Half-width (do not use) |
|:-----|:-----------|:------------------------|
| Comma | 、 | , |
| Period | 。 | . |
| Middle dot | ・ | · |
| Parentheses | （） | () |

**Exception:** Use half-width punctuation inside code, URLs, and backticked text.

## Brackets

| Bracket | Usage |
|:--------|:------|
| 「」 | Quoting UI labels, user input, or short phrases in prose |
| （） | Supplementary explanation or clarification, e.g., ナレッジベース（knowledge base） |
| 【】 | Strong visual emphasis in headings or labels; rare in body text |

## Emphasis

Do not use italic emphasis (`*text*`) in Japanese text. CJK italic rendering is poor in most fonts. Use bold (`**text**`) instead when emphasis is needed.

When bold text is adjacent to Japanese characters, insert a space on each side:

| Correct | Incorrect |
|:--------|:----------|
| サイドバーの **Studio** タブ | サイドバーの**Studio**タブ |
| **高品質** モードで索引 | **高品質**モードで索引 |
| **公開する** をクリック | **公開する**をクリック |

No space is needed when bold text is adjacent to punctuation or the start of a line.

## Links

When link text is adjacent to Japanese characters, insert a space on each side:

| Correct | Incorrect |
|:--------|:----------|
| 詳細は [環境変数](/path) を参照してください | 詳細は[環境変数](/path)を参照してください |
| 代わりに [回答](/path) ノードを使用 | 代わりに[回答](/path)ノードを使用 |

No space is needed when link text is adjacent to punctuation.

For cross-links to other documentation pages, change the `/en/` path prefix in the English source to `/ja/`.

Same-page anchors keep CJK characters and full-width punctuation (`：`, `・`) as-is, not stripped or hyphenated: `## 例：コンテンツレビューワークフロー` → `(#例：コンテンツレビューワークフロー)`. Latin letters still lowercase and spaces still become hyphens, as in English headings.

### API Reference Cross-Links

In OpenAPI spec descriptions, cross-links carry the language prefix and English slugs — identical to the English URL except the prefix: `/ja/api-reference/{en-tag-kebab}/{en-summary-kebab}`. Translate the link text; never translate the URL segments.

| English | Japanese |
|:--------|:---------|
| `[Get Human Input Form](/en/api-reference/human-input/get-human-input-form)` | `[人間の入力フォームを取得](/ja/api-reference/human-input/get-human-input-form)` |

## Katakana Conventions

Use katakana for foreign loanwords and technical terms that have established katakana equivalents. Refer to the glossary for standard translations.

When a loanword ending in "-er", "-or", "-ar" is written in katakana, follow the Microsoft Language Portal convention: include the trailing long vowel mark (ー) for words of 3 morae or fewer, omit it for longer words.

| English | Katakana |
|:--------|:---------|
| server | サーバー |
| parameter | パラメータ |
| provider | プロバイダー |

### Middle Dot (・)

Use ・ to separate katakana words **only** when needed for readability:

- **Established compound terms:** No middle dot. Follow the glossary.
  e.g., ワークフロー, ナレッジベース, テキストジェネレーター, モデルプロバイダー
- **Three or more words where boundaries are unclear:** Use middle dot.
  e.g., ケース・バイ・ケース
- **Proper noun + common noun:** Use middle dot.

## Numbers

- Use Arabic numerals, not kanji numerals, for technical content.
- Use half-width numbers even in Japanese text.

## Full-Width vs Half-Width

- **Numbers:** Always half-width (1, 2, 3). Never full-width (１, ２, ３).
- **Latin letters:** Always half-width (A, B, C). Never full-width (Ａ, Ｂ, Ｃ).
- **Spaces:** Always half-width. Never use full-width spaces (　).
- **Punctuation:** Full-width for Japanese punctuation; half-width inside code and URLs.

## Headings

Use noun phrases for headings, not full sentences.

| Correct | Incorrect |
|:--------|:----------|
| プロンプトの作成 | プロンプトを作成します |
| 検索設定 | 検索設定について |

## Lists

All items in a list must use the same grammatical ending. Choose one pattern per list:

| Pattern | Example |
|:--------|:--------|
| Noun/noun phrase (concise) | Docker のインストール |
| Plain verb (常体) | Docker をインストールする |
| Polite verb (敬体) | Docker をインストールします |

Never mix these within a single list.

## Sentence Length

Aim for **50 characters or fewer** per sentence. Sentences beyond 80 characters should be split. If a sentence has more than one に/は/が clause, it likely needs splitting.

## Honorifics

Use minimal honorifics. Be polite but not overly formal.

| Recommended | Avoid |
|:------------|:------|
| 確認してください | ご確認ください |
| 参照してください | ご参照ください |
| 入力してください | ご入力ください |

**Exception:** ご利用 is idiomatic and reads naturally (e.g., ご利用のブラウザ).

## Translation Disclaimer

Every translated page must include the translation disclaimer directly below the frontmatter, before any body content:

```mdx
> このドキュメントは AI によって自動翻訳されています。不正確な部分がある場合は、[英語版](/en/path/to/page) を参照してください。
```

Keep the disclaimer regardless of whether the page has been human-reviewed. The English source is always the canonical version, and readers benefit from a consistent pointer to it on every translated page.

**Exception:** Pages whose frontmatter sets `mode: "custom"` or `mode: "frame"` (the chrome-less landing pages: `home.mdx`, the two `use-dify/getting-started/introduction.mdx` pages, and `self-host/deploy/overview.mdx`) carry no disclaimer. Do not add one when creating or updating these pages.

## Plan Tip Callouts

A plan `<Tip>` on a Cloud page (`writing-guides/style-guide.md` § Paid Feature Callouts) ends with a sentence that points to the pricing page, not a bare 詳細 link, which reads as a word-for-word "Learn more." Keep the plan names in English, as plain text:

```mdx
<Tip>
…は Professional と Team で利用できます。詳しくは [料金プラン](https://dify.ai/jp/pricing) を参照してください。
</Tip>
```

## Enterprise Tip Callouts

The paid-feature `<Tip>` pattern (`writing-guides/style-guide.md` § Paid Feature Callouts) has a standard Japanese rendering. Keep "Dify Enterprise" in English, keep the contact-sales URL unchanged, and link the words that name the capability to the Enterprise docs page under `/ja/`:

```mdx
<Tip>
Dify Enterprise では、[…](https://enterprise-docs.dify.ai/ja/…)…できます。詳しくは [営業担当](https://share-na2.hsforms.com/176RpklY3TLeHo6qmuAdRKQ40s9fk) までお問い合わせください。
</Tip>
```

When the Tip also names Dify Cloud, the close covers both products. With paid Cloud plans only: [Dify Cloud の料金](https://dify.ai/ja/pricing) を確認するか、Dify Enterprise については [営業担当](https://share-na2.hsforms.com/176RpklY3TLeHo6qmuAdRKQ40s9fk) までお問い合わせください。 When the Sandbox plan includes the capability: [Dify Cloud で無料で試せます](https://cloud.dify.ai)。

## Who Can Do This? Blocks

The permission block (`writing-guides/style-guide.md` § Permission Requirements) has a standard Japanese rendering. Custom-role lines (Enterprise) use a collapsible `<Accordion>` that exposes the default roles in the title; fixed-role lines (Community Edition and Dify Cloud) and Enterprise Owner-only actions use a matching non-collapsible `<Callout>`:

```mdx
<Accordion icon="user-lock" className="who-can" title="実行可能：オーナー、管理者（または該当権限を持つメンバー）">
その他のメンバーには `認証情報を編集・削除` 権限が必要です。
</Accordion>
```

```mdx
<Callout icon="user-lock" className="who-can who-can-static">
実行可能：オーナー、管理者、エディター
</Callout>
```

| English | Japanese |
|:--------|:---------|
| `Who can do this: Owner, Admins, and Editors` | `実行可能：オーナー、管理者、エディター` |
| `Who can do this: Owner, Admins, and the Editor who created the app` | `実行可能：オーナー、管理者、アプリを作成したエディター` |
| `Who can do this: Owner only` | `実行可能：オーナーのみ` |
| `Who can do this: Owner, Admins (or members with permission)` | `実行可能：オーナー、管理者（または該当権限を持つメンバー）` |
| `Who can do this: Owner, Admins, Editors, creator (conditions apply)` | `実行可能：オーナー、管理者、編集者、作成者（条件あり）` |
| Anyone else needs `<Permission>`. | その他のメンバーには `<権限>` 権限が必要です。 |
| Anyone else needs `<Permission>` on the app. | その他のメンバーにはアプリに対する `<権限>` 権限が必要です。 |
| Anyone else needs `<A>` and `<B>`. | その他のメンバーには `<A>` と `<B>` の両方が必要です。 |
| Anyone else needs all of these permissions: | その他のメンバーには次の権限がすべて必要です： |
| Opening a run's details also needs `Create apps`. | 実行の詳細を開くには、`アプリを作成` 権限も必要です。 |
| Additional permissions by action: (`Action \| Additional permissions`) | 操作ごとの追加権限：（`操作 \| 追加権限`） |
| Permissions vary by action. Anyone else needs the permissions below: (`Action \| Default roles \| Permissions`) | 操作によって必要な権限が異なります。その他のメンバーには以下の権限が必要です：（`操作 \| デフォルトロール \| 必要な権限`） |

Use `実行可能：` (full-width colon, no trailing space) as the prefix, and full-width parentheses with no leading space for the suffix (`（または該当権限を持つメンバー）`, or `（条件あり）` when sub-actions have different default roles). Role names follow the glossary on Community Edition and Dify Cloud pages (エディター for Editor) and the Enterprise glossary on Enterprise pages from 3.11.x (編集者). Permission names are the console's Japanese labels in inline code.

UI instructions follow the style guide's § Patterns to Use, **Starting surfaces and UI verbs**. When the English leads with a starting surface, use 「<画面> で **<項目>** をクリックします。」 (or 「<画面> で **A** > **B** をクリックします。」 for a path), with surfaces **<ナビゲーションのラベル>** で, アプリで, ナレッジベースで, and **設定** で (as in 「**連携** で **ツールプラグイン** をクリックします。」); when the English leads with a goal, keep natural Japanese clause order. Use the navigation's label, which can differ from the page heading: the navigation says 連携 where the Integrations page heading says 統合. For the verbs, use クリック for click, 選択 for select, チェックを外す for clear, 移動 for go to, オンにする and オフにする for turn on and turn off, and ダイアログ for dialog.

## Translatable Elements

These elements must be translated, not left in English:

- **Component titles and text:** Translate the `title` of `<Tab>`, `<Step>`, `<Accordion>`, and `<Card>`, and the `tip` of `<Tooltip>`. A title that contains a UI label uses the Japanese UI label from the glossary.
- **Frame captions and image alt text:** Translate both `<Frame caption="...">` and `![alt text]`.
- **Bold UI labels:** When a UI label appears in **bold**, use the official Japanese translation from `web/i18n/locales/ja-JP/` (`web/i18n/ja-JP/` on the 1.17.x lines). Refer to the glossary. For labels not in the glossary, resolve the exact i18n key first (see the glossary's UI Labels section), then take the value at that key — never match by value across namespaces.
- **Prompt examples:** Translate natural language text inside code blocks (using です/ます form). Keep variable placeholders (`{{variable_name}}`) unchanged.

Configured values the product returns as entered, such as a moderation preset reply, stay in English: they're settings the reader enters, not text the page narrates.

## App-Type Names: Workflow and Chatflow

The **Workflow** and **Chatflow** app types stay in English, like Agent. Add アプリ when naming the app (「Workflow アプリ」「Chatflow アプリ」). Use ワークフロー only for the lowercase collective sense: the workflow engine, workflow-backed runs, workflow nodes, and endpoints shared across app types. Never write ワークフロー for the Workflow app type, or チャットフロー for Chatflow. Exception: a bold quote of the type-selector UI label mirrors the product UI string (the ja UI labels the types ワークフロー/チャットフロー), e.g. **ワークフロー** を選択.

## Cross-Reference Anchors

A heading or tab that carries an explicit stable anchor (`{#stable-id}`, a Tab `id` attribute, or an `<a id>` element — see the formatting guide § Stable Anchors) keeps the same English ID in every language. Link to it with that ID, never a translated slug, and never remove the ID when translating.

For headings without an explicit ID, the link's `#slug` must match the **translated** text, not the English original. Mintlify generates slugs from the source text, so an untranslated anchor will break the link. This applies to both heading anchors and Tab title anchors (`<Tab title="...">` values).

| English source | Japanese translation |
|:---------------|:---------------------|
| `external-knowledge-api#response` | `external-knowledge-api#レスポンス` |
| `setting-indexing-methods#setting-the-retrieval-setting` | `setting-indexing-methods#検索設定の指定` |

## Em Dashes

Avoid using `—` or `——` in Japanese text. Restructure instead:

| Instead of | Use |
|:-----------|:----|
| A—B—C | A、つまり B。C |
| データベース、ファイルシステム—これらを | データベースやファイルシステムなどを |

## Translation Quality

### Translate Meaning, Not Structure

The single most important rule: after understanding what an English sentence says, write the Japanese from scratch as if you were writing it natively. Do not preserve English clause order, modifier chains, or connector words just because they appear in the source. Fidelity to natural Japanese always outranks fidelity to English structure.

Before finalizing any sentence, ask: "Would a Japanese technical writer actually write this?" If the answer is no, rewrite.

### Patterns to Eliminate

These constructions immediately mark output as machine-translated:

| English source | Translationese (avoid) | Natural Japanese |
|:---------------|:-----------------------|:-----------------|
| If your team maintains its own RAG system, you can connect... | あなたのチームが独自の RAG システムを維持している場合、接続できます... | 自社で RAG システムを運用している場合、接続できます... |
| When your application runs, Dify sends... | アプリケーションが実行されるとき、Dify は送信します | アプリケーション実行時、Dify は送信します |
| You can connect these external sources to Dify | あなたはこれらの外部ソースを Dify に接続することができます | これらの外部ソースを Dify に接続できます |
| The API service you registered | あなたが登録した API サービス | 登録した API サービス |

Specific patterns to drop or shorten when context allows:

- **Drop redundant 「あなたの／あなたが」 only when ownership is unambiguously clear.** Japanese naturally omits subjects more than English, but keep the possessive when the sentence subject shifts, when the referent could be misread, or when the clause describes an action the reader performs. Over-dropping creates ambiguity.
- **Drop 「〜することができます」.** Use `〜できます` directly. The longer form is verbose and translationese.
- **Drop 「〜とき／〜場合」 wrappers** around simple time clauses when 「〜時」 suffix or noun-form works. `実行時` is cleaner than `実行されるとき`.
- **Avoid stacked 「の」.** 「あなたのチームのRAGシステムの設定」 reads as MT; restructure into shorter phrases.

### Other Quality Issues

- **Missing CJK-Latin spaces in prose.** Follow [CJK-Latin Spacing](#cjk-latin-spacing), including its carve-out for literal UI labels.
- **Literal English syntax.** Restructure English relative clauses and long modifier chains into natural Japanese clause order.
- **Inconsistent terminology.** Always follow the glossary. Do not alternate between different translations of the same term.
- **Over-translation.** Brand names, feature names, API parameter names, and code identifiers must remain in English.
- **Passive voice overuse.** Japanese prefers active constructions. Avoid literal passive translations (〜される) when an active form is more natural.
- **Register mixing.** Never mix です/ます and だ/である within a single page.
