# Dify Documentation Glossary

Standard terminology for Dify documentation. Single source of truth for writers and translators, human and AI alike.

---

## General Terms

Terms appear in body text exactly as written in this table. Capitalize them further only when external rules require it (start of a sentence, title case headings).

### Core Concepts

| English | Chinese | Japanese | Notes |
|:--------|:--------|:---------|:------|
| Workflow | Workflow | Workflow | Dify app type; stays English in zh/ja (like Agent). |
| Workflow app | Workflow 应用 | Workflow アプリ | Explicit form of the Workflow app type; contrast with lowercase "workflow" below. |
| Chatflow | Chatflow | Chatflow | Dify app type; stays English in zh/ja. |
| Chatflow app | Chatflow 应用 | Chatflow アプリ | Explicit form of the Chatflow app type. |
| agentic workflow | Agentic 工作流 | Agentic ワークフロー | English prose: lowercase, plural as needed. zh and ja keep the English word untranslated and capitalized, as the trees already do. |
| workflow | 工作流 | ワークフロー | Always lowercase in English. Collective/engine sense: workflow-backed runs, workflow nodes, the workflow engine, and endpoints shared across app types. Localizes in zh/ja; the Workflow app type stays English. |
| workflow tool | 工作流工具 | ワークフローツール | A Workflow app published as a tool. Lowercase in prose. |
| Agent | Agent | Agent | Dify App type (alongside Workflow, Chatflow, etc.) that autonomously uses tools |
| Agent app | Agent 应用 | Agent アプリ | Explicit form of the Agent app type; use when context could confuse it with the Agent workflow node |
| coding agent | 编码 Agent | コーディングエージェント | An AI coding assistant, such as one the user sets up with the difyctl skill; distinct from the Agent app type. Lowercase in English prose. |
| Legacy Agent | 旧版 Agent | レガシー Agent | The classic app type's UI deprecation badge, and its docs name wherever the new Agent supersedes it (nav, API guide titles, spec app-type labels). The node level stays Classic Agent / New Agent: the classic node is Chatflow's default, not legacy. In running prose, lowercase like "the new Agent": "a legacy Agent app"; capitalized only as a label (the badge, nav, titles, the spec's app-type lists). |
| Text Generator | 文本生成应用 | テキストジェネレーター | |
| knowledge base | 知识库 | ナレッジベース | Always lowercase unless at sentence start |
| plugin | 插件 | プラグイン | Still valid in developer contexts (building plugins). In user-facing docs, prefer "integration" when referring to the Integrations hub; use "plugin" only for tool plugins or the develop-plugin tree. |
| integration | 集成 | 統合 | An installable extension from the Integrations hub: a model provider, tool, data source, trigger, agent strategy, or extension. Lowercase in English prose; capitalized only as the UI label **Integrations**. ja prose uses 統合, but a click path from the main nav starts at **連携** (navigation.mainNav.integrations). For developer contexts, see "plugin". |
| Dify tool | Dify 工具 | Dify ツール | |
| workspace | 工作空间 | ワークスペース | |
| template | 模板 | テンプレート | Published app that others can download from Dify Marketplace and use |
| web app | Web 应用 | Web アプリ | The published app interface end users see; lowercase in English body text. When naming a UI element rather than the concept, use the on-screen label verbatim instead; see the UI Labels section. |
| end user | 终端用户 | エンドユーザー | Person interacting with a published web app; not a workspace member |
| app user | 应用用户 | アプリユーザー | A web app user whose own third-party account a tool uses under **App user** authorization; the UI's term on that surface. Elsewhere, use "end user" or "web app user". Lowercase in English prose. |

### Models

| English | Chinese | Japanese | Notes |
|:--------|:--------|:---------|:------|
| model | 模型 | モデル | |
| model provider | 模型供应商 | モデルプロバイダー | |
| LLM | LLM | LLM | Large language model. Body text writes "LLM" in all three languages. Spell the term out only to explain it at its first mention on a page: large language model (LLM), 大语言模型（LLM）, 大規模言語モデル（LLM）. |
| chat model | 对话模型 | チャットモデル | Models that support role-based conversations (System/User/Assistant) |
| completion model | 文本续写模型 | 補完モデル | Models designed for simple text continuation |
| embedding model | 嵌入模型 | 埋め込みモデル | |
| text embedding model | 文本嵌入模型 | テキスト埋め込みモデル | Models that convert text into vector representations |
| multimodal embedding model | 多模态嵌入模型 | マルチモーダル埋め込みモデル | Models that convert text and images into vector representations |
| rerank model | 重排序模型 | リランクモデル | Models that reorder retrieval results by relevance |
| reasoning model | 推理模型 | 推論モデル | Models that output thinking process before final response |
| moderation model | 内容审核模型 | モデレーションモデル | Models that detect and filter inappropriate content |
| TTS model | 文字转语音模型 | TTSモデル | Text-to-speech models |
| Speech2Text model | 语音转文字模型 | 音声認識モデル | Speech-to-text models |
| token | token | トークン | The unit a model counts in input and output. For a token that authenticates requests, see access token. |
| API token | API 令牌 | APIトークン | |
| access token | 访问令牌 | アクセストークン | A token that authenticates requests to Dify, such as a console session's access token, the token a `difyctl` sign-in issues, or one created on the **Access Tokens** settings page. Where English prose says just "token" for one, zh writes 令牌 and ja トークン, never the Latin "token". Identifiers such as `tokens.yml` and `DIFY_TOKEN` stay as written. |
| personal access token | 个人访问令牌 | 個人アクセストークン | An access token a member creates on their account page for `difyctl` to use in place of a sign-in. Lowercase in English prose. |
| API key | API 密钥 | API キー | A secret key that authenticates API calls, such as a model provider's key or a Dify Service API key. Lowercase "key" in English prose. zh prose writes API 密钥 even where a zh UI label reads "API Key"; bold UI labels keep their own form. |
| credential | 凭据 | 認証情報 | The saved authentication details, such as an API key or an OAuth authorization, that Dify uses to call a model provider, tool, or data source. Not 凭证 (zh) or 資格情報 (ja). |
| custom model | 自定义模型 | カスタムモデル | A model added to a provider by hand with **Add Model**, as opposed to the models the provider predefines. Lowercase in prose. |
| prompt | 提示词 | プロンプト | |
| system instruction | 系统指令 | システムインストラクション | Defines the model's behavior and role |
| user message | User 消息 | ユーザーメッセージ | Passes user input or provides example queries |
| assistant message | Assistant 消息 | アシスタントメッセージ | Provides example responses to guide model behavior |
| model tag | 模型标签 | モデルタグ | Indicators of model capabilities (Vision, Tool Call, context window, etc.) |

### Nodes

| English | Chinese | Japanese | Notes |
|:--------|:--------|:---------|:------|
| node | 节点 | ノード | |
| User Input | 用户输入 | ユーザー入力 | Start node; collects information from end users during application runtime |
| Output | 输出 | 出力 | End node for Workflows; defines output variables |
| Answer | 直接回复 | 回答 | End node for Chatflows; streams response text to the user |
| LLM | LLM | LLM | Node that calls large language models to generate responses |
| Knowledge Retrieval | 知识检索 | 知識検索 | Retrieves relevant information from knowledge bases. Use this name for the node; generic retrieval prose may use descriptive wording. |
| Question Classifier | 问题分类器 | 質問分類器 | Classifies user input into categories using an LLM |
| IF/ELSE | 条件分支 | IF/ELSE | Splits workflow into branches based on conditions |
| Code | 代码执行 | コード実行 | Executes custom Python or JavaScript code |
| Template | 模板转换 | テンプレート | Transforms data using Jinja2 templates |
| HTTP Request | HTTP 请求 | HTTP リクエスト | Sends HTTP requests to external APIs |
| Variable Aggregator | 变量聚合器 | 変数集約器 | Aggregates multi-branch variables into one |
| Variable Assigner | 变量赋值 | 変数代入 | Assigns values to conversation/environment variables |
| Tool | 工具 | ツール | Calls external tools and services |
| Parameter Extractor | 参数提取器 | パラメータ抽出 | Extracts structured parameters from natural language using an LLM |
| Iteration | 迭代 | イテレーション | Processes array items sequentially |
| Loop | 循环 | ループ | Repeats steps until a condition is met |
| Doc Extractor | 文档提取器 | テキスト抽出 | Extracts text content from document files |
| List Operator | 列表操作 | リスト処理 | Filters, sorts, and limits list data |
| Agent | Agent | Agent | Workflow node (distinct from Agent app type above) |
| Classic Agent | 经典 Agent | クラシック Agent | Docs name for the original Agent node's tab on the two-tab nodes page; Chatflow's default and fully supported, not legacy. In prose, lowercase adjective: the classic Agent node |
| New Agent | 新 Agent | 新しい Agent | Docs name for the new-generation Agent node's tab; the product labels the node plain Agent with a BETA chip. In prose, lowercase adjective: the new Agent node |
| Human Input | 人工介入 | 人間の入力 | Pauses workflow execution to request human review or decisions |
| Trigger | 触发器 | トリガー | Umbrella term for entry nodes that start a workflow automatically. Concrete types: Schedule Trigger, Webhook Trigger, Integration Trigger. |
| Schedule Trigger | 定时触发器 | スケジュールトリガー | Triggers workflow execution on a cron schedule |
| Webhook Trigger | Webhook 触发器 | Webhook トリガー | Triggers workflow execution via incoming HTTP webhook |
| Integration Trigger | 集成触发器 | インテグレーショントリガー | Triggers workflow execution from an integration; renamed from "Plugin Trigger" in v1.15.0 |
| Command | 命令 | コマンド | Executes commands in the sandboxed runtime environment |
| Upload File to Sandbox | 上传文件至沙盒 | サンドボックスへのファイルアップロード | Uploads files to the sandboxed runtime environment |

### Knowledge & Retrieval

| English | Chinese | Japanese | Notes |
|:--------|:--------|:---------|:------|
| knowledge base | 知识库 | ナレッジベース | Always lowercase unless at sentence start |
| agent knowledge base | Agent 知识库 | Agent ナレッジベース | Lowercase "agent" in English prose; the UI names the product Agent Knowledge Base. |
| classic knowledge base | 经典知识库 | 従来型ナレッジベース | Lowercase in prose; the knowledge base type that agent knowledge bases sit beside. |
| golden question | 参考问题 | 評価用の基準質問 | A question paired with the chunks it should return; the UI tab is Golden questions (knowledge-quality.qualityPage.goldenTab). In ja, write 基準質問 where the phrase already says 評価, as in 基準質問による評価. |
| knowledge pipeline | 知识流水线 | ナレッジパイプライン | Lowercase in prose. |
| chunk | 分段 | チャンク | Use "chunk" not "segment"; a segment of text resulting from the chunking process |
| chunking | 分段 | チャンキング | Use "chunking" consistently; avoid "segmentation" or "splitting" |
| chunker | 分段器 | チャンカー | Generic noun for a chunking node; name a specific node by its canvas label. |
| retrieval | 检索 | 検索 | Always lowercase in body text |
| retrieval (Agent Configure) | 检索 | ナレッジ検索 | In an Agent's knowledge retrieval settings, what each classic knowledge base is added as: one or more knowledge bases under one name, description, and settings. Countable in English (a retrieval); zh counts it 一项检索. ja writes ナレッジ検索, like the UI field ナレッジ検索の名前; a search itself stays 検索 (1 回の検索). |
| retrieval mode | 检索模式 | 検索モード | Strategy for finding and ranking relevant chunks |
| indexing | 索引 | インデックス | Use "Index Method" consistently in documentation |
| index method | 索引方式 | インデックス方法 | Matches the UI label Index Method (dataset-creation.stepTwo.indexMode). |
| embedding | 嵌入 | 埋め込み | |
| metadata | 元数据 | メタデータ | |
| delimiter | 分隔符 | デリミタ | The character or sequence used to split text during chunking |
| maximum chunk length | 最大分段长度 | 最大チャンク長 | The maximum size of each chunk in characters |
| chunk overlap | 分段重叠 | チャンクオーバーラップ | Characters overlapping between adjacent chunks; specific to General mode |
| General mode | 通用模式 | 汎用モード | Single-tier chunking where all chunks use the same settings |
| Parent-child mode | 父子模式 | 親子モード | Two-tier hierarchical chunking strategy |
| parent chunk | 父分段 | 親チャンク | Larger text blocks that provide context to the LLM |
| child chunk | 子分段 | 子チャンク | Smaller, fine-grained pieces used for semantic search |
| Paragraph mode | 段落模式 | 段落モード | Parent chunk creation mode that splits documents into multiple chunks |
| Full Doc mode | 全文档模式 | 全文書モード | Parent chunk creation mode where the entire document is a single chunk; capitalize "Full Doc" |
| pre-processing | 预处理 | 前処理 | Text cleaning operations before chunking; use "pre-processing" (noun) or "pre-process" (verb) |
| Summary Auto-Gen | 摘要自动生成| 要約自動生成 | Feature that automatically generates summaries for chunks |
| Top K | Top K | Top K | Number of most relevant chunks to retrieve |
| score threshold | 分数阈值 | スコアしきい値 | Minimum similarity score required for chunks to be included |
| similarity score | 相似度分数 | 類似度スコア | Use "similarity score" consistently; avoid "relevance score" |
| scanner | 扫描服务 | スキャナー | A malware scanning service connected under File Security Scan |

### Configuration & Parameters

| English | Chinese | Japanese | Notes |
|:--------|:--------|:---------|:------|
| variable | 变量 | 変数 | |
| environment variable | 环境变量 | 環境変数 | |
| Top P | Top P | Top P | |
| context variable | 上下文变量 | コンテキスト変数 | Variables injected to provide additional information to the LLM node |
| conversation memory | 对话记忆 | 会話メモリ | Feature that retains recent chat history (Chatflows only) |
| window size | 窗口大小 | ウィンドウサイズ | Controls how many recent exchanges to retain in memory |
| structured output | 结构化输出 | 構造化出力 | Feature that enforces JSON schema for reliable formatting |
| input field | 输入字段 | 入力フィールド | Form fields where people provide requested information |
| request form | 请求表单 | リクエストフォーム | The form sent to recipients asking for input/review; use "request form" not "request page" |
| Assemble Variable | 变量组装 | 変数アセンブル | On-demand data transformation using natural language descriptions |
| blocking mode | 阻塞式返回 | ブロッキングモード | API `response_mode` value; returns results after execution completes |
| streaming mode | 流式返回 | ストリーミングモード | API `response_mode` value; returns results progressively via SSE |

### Agent

| English | Chinese | Japanese | Notes |
|:--------|:--------|:---------|:------|
| Max Iterations | 最大迭代次数 | 最大反復回数 | Limits the maximum number of reasoning loops and tool actions. The classic Agent app setting is a different string, "Maximum Iterations" (`app-debug.agent.setting.maximumIterations.name`). |
| build chat | 构建对话 | ビルドチャット | One conversation in Build mode; prose term with no UI string |
| build note | 构建笔记 | ビルドノート | The agent's auto-generated `build_note.md` record of what it set up in Build mode |
| artifact | 产物 | 成果物 | Generic industry term, one fixed rendering; zh may add the English gloss 产物（Artifacts）on first use |
| Dify agent | Dify Agent | Dify エージェント | An agent built in Dify, as opposed to an external agent. Lowercase "agent" in English prose; matches the Dify agents tab. |
| external agent | 外部 Agent | 外部エージェント | An agent that runs outside Dify and connects over A2A. Lowercase in English prose; matches the External agents tab. |
| A2A | A2A | A2A | The Agent2Agent protocol external agents use. Never translated. |
| Agent Card | Agent Card | Agent Card | The A2A profile an agent publishes. Kept in English and capitalized in all languages; short form Card. |
| skill (Agent Card) | skill | スキル | An entry in an Agent Card's `skills` list: one thing the agent can do. Not a Dify Skill; Chinese keeps it lowercase. |
| Task (A2A) | Task | Task | The A2A object for one unit of work. Capitalized and kept in English in all languages, to keep it apart from the task an Agent node gives (任务 / タスク). |
| Message (A2A) | Message | Message | The A2A object for one message. Same rule as Task. |
| part (A2A) | part | part | One piece of an A2A Message or Artifact: text, a file, or JSON. Lowercase in English prose; kept in English in zh and ja to match the `parts` field. An A2A artifact follows the artifact row above. |
| wait limit | 等待时限 | 待機上限 | How long an Agent node waits for an external agent; matches the Wait limit field. |
| time budget | 时间预算 | 時間予算 | The time all external agent calls in one workflow run share. |
| Traceability | Traceability | Traceability | The A2A extension an agent declares to return the steps it took. A name; never translated. |

### Skills

| English | Chinese | Japanese | Notes |
|:--------|:--------|:---------|:------|
| skill | Skill | スキル | Self-contained package of instructions and supporting files for one reusable task. Chinese keeps the product term in English; do not translate it as 技能. |
| skill library | Skill 库 | スキルライブラリ | Workspace-wide collection of shared skills. |
| embedded skill | 内嵌 Skill | 埋め込みスキル | Descriptive docs term for a skill that belongs to one agent and does not follow updates from the skill library. Not a UI label. |
| Skill Builder | Skill Builder | Skill Builder | Product feature and UI name; keep it in English in all languages. |

### Infrastructure

| English | Chinese | Japanese | Notes |
|:--------|:--------|:---------|:------|
| self-hosted | 自部署 | セルフホスト | deployment term (not an edition); ja keeps セルフホスト, zh uses 自部署 |
| SaaS | SaaS | SaaS | generic term; for Dify's hosted product use Dify Cloud (not "Dify SaaS" / "the SaaS version") |
| Dify Cloud | Dify Cloud | Dify Cloud | product name; English in all languages |
| Dify Enterprise | Dify Enterprise | Dify Enterprise | edition name; English in all languages |
| Dify Premium | Dify Premium | Dify Premium | edition name; English in all languages |
| Community Edition | Community Edition | Community Edition | edition name; English in all languages |
| Docker | Docker | Docker | |
| sandbox | 沙箱 | サンドボックス | |
| API | API | API | |
| runtime | 运行时 | ランタイム | The execution environment for workflow nodes |
| classic runtime | 经典运行时 | クラシックランタイム | Original lightweight execution environment focused on speed and token efficiency |
| sandboxed runtime | 沙盒运行时 | サンドボックスランタイム | Enhanced execution environment with file system access and autonomous tool installation |
| file system | 文件系统 | ファイルシステム | Sandboxed file access for reading/writing during execution |

### Marketplace

| English | Chinese | Japanese | Notes |
|:--------|:--------|:---------|:------|
| Marketplace | Marketplace | マーケットプレイス | Dify Marketplace, where plugins and app templates are published and installed. zh keeps the English name, as the zh UI does (navigation.mainNav.marketplace). The full name is Dify Marketplace / Dify Marketplace / Dify マーケットプレイス (plugin.marketplace.difyMarketplace). |
| Creator Center | 创作者中心 | クリエイターセンター | Interface for managing template submissions and publications |

### Workspace Roles

Role names are not i18n strings: the members page shows the names the members API returns. On Community Edition and Dify Cloud those are the role IDs (`owner`, `admin`, `editor`, `normal`), untranslated in every UI language, so docs write the names below. Capitalize a name when it names the role (the Editor role); descriptive prose stays lowercase (the workspace owner). Enterprise role names come from the RBAC service, not from this table.

| English | Chinese | Japanese | Notes |
|:--------|:--------|:---------|:------|
| Owner | 所有者 | オーナー | |
| Admin | 管理员 | 管理者 | |
| Editor | 编辑者 | エディター | |
| Normal | 普通成员 | メンバー | zh 普通成员 keeps the role apart from 成员, any workspace member. |

### Human Input and IM

| English | Chinese | Japanese | Notes |
|:--------|:--------|:---------|:------|
| IM | IM | IM | Instant messaging app connected in **Channels** (Slack, Feishu/Lark, Microsoft Teams, DingTalk, WeCom). Spell it out as "IM (instant messaging app)" at its first mention on a page. |
| IM identity | IM 身份 | IM アカウント | A person's account in the connected IM, bound to a workspace contact. zh follows the UI ("绑定 IM 身份"); ja has no UI string at dify 803f5d3d9c. |
| bind / binding | 绑定 | バインド | Pairing an IM identity with a contact, by a sync or by hand. ja follows the UI ("IM バインド"). |
| external contact | 外部联系人 | 外部連絡先 | Contact outside the workspace, reached by email only. zh follows the UI ("添加外部联系人"); the ja UI shows only 外部. |
| card | 卡片 | カード | A request shown as an interactive form inside the IM, answered there. |
| link message | 链接消息 | リンクメッセージ | A request sent as a message with a link to the form, answered in Dify. On the DingTalk and WeCom pages, the body says *a text message with a link* (zh 带链接的文本消息, ja リンク付きのテキストメッセージ), since that's all members get there. On the DingTalk page, never use 链接消息 (zh) or リンクメッセージ (ja): DingTalk uses that name for a different message type. |
| new Human Input node | 新版人工介入节点 | 新しい人間の入力ノード | The node behind the IM features. Follows the UI's migration wording. |
| old Human Input node | 旧版人工介入节点 | 旧バージョンの人間の入力ノード | The earlier node; still available. Follows the UI's migration wording. |

### Evaluation

| English | Chinese | Japanese | Notes |
|:--------|:--------|:---------|:------|
| evaluation | 评测 | 評価 | Running a test set through an app, snippet, knowledge base, or Agent and scoring the results on chosen metrics. Lowercase in prose; bold **Evaluation** only for the sidebar entry. zh follows the UI (评测); ja follows the UI's 評価ワークフロー. |
| test set | 测试集 | テストセット | The XLSX or CSV file of test cases an evaluation runs. zh follows the UI (下载测试集模版). |
| test case | 测试用例 | テストケース | One row of a test set. The template's field help says "test row"; docs write test case for the concept and row when pointing at the file or the results. |
| judge model | 判定模型 | 判定モデル | The LLM that scores each test case. Lowercase in prose; bold **Judge Model** only for the field. zh follows the UI; the ja UI label is untranslated at dify f0aa7e6152. |
| metric | 指标 | 指標 | What an evaluation scores, such as Faithfulness or Task Completion. zh follows the UI (添加指标). |
| judgment condition | 判定条件 | 判定条件 | A threshold a test case's score must meet to pass. zh follows the UI (判定条件). |
| reference answer | 参考答案 | 参照回答 | The answer written in a test set's `expected_output` column, which some metrics compare with. zh follows the UI's field help (参考答案). |
| success criteria | 成功标准 | 成功基準 | What an agent must get done, listed in a test set's `success_criteria` column for Task Completion. |
| evaluation workflow | 评测工作流 | 評価ワークフロー | A Workflow app published to act as a custom evaluator. Lowercase in prose. Follows the UI (发布为评测工作流, 評価ワークフローとして公開). |
| custom evaluator | 自定义评测器 | カスタム評価器 | An evaluation workflow used in an evaluation to score by your own rules. Follows the UI (zh 自定义评测器 in most strings; one dialog says 自定义评估器). |
| custom metric | 自定义指标 | カスタム指標 | An output of a custom evaluator, used like a built-in metric. zh follows the UI (自定义指标); the ja UI label is untranslated at dify f0aa7e6152. |
| snippet | Snippet | スニペット | A reusable group of workflow nodes, published and added to workflows. zh keeps the English word, capitalized; ja follows the UI (snippet.typeLabel). |

## UI Labels

Terms in this section must match the Dify product interface exactly. Record the string stored at the key, even when the UI changes its case on screen (Web apps shows as WEB APPS). When these terms appear **bolded** in documentation, translations MUST use the corresponding UI string from the product. Add a row only after confirming the key's value is the rendered label at its usage site, not an aria-label, tooltip, or placeholder.

For a label not yet in this table, resolve its exact i18n key before writing any language's form: find the key whose en-US value matches on the surface you are documenting — several keys often share one value, so trace the rendering component to disambiguate (`git grep -nF '<key>' "$REF" -- 'web/app/**'`, `$REF` pinned per writing-guides/index.md § "Syncing the Dify codebase safely"; components often reference the key without its file prefix, so retry with the suffix — `menus.apps` for `common.menus.apps` — when there are no hits) — then take each language from that key. Never pick a translation by matching values across namespaces; a label whose key you cannot identify is unverified and must be flagged, not approximated.

### Sidebar & Navigation

| English (UI) | Chinese (UI) | Japanese (UI) | i18n Key | Notes |
|:-------------|:-------------|:--------------|:---------|:------|
| Home | 主页 | ホーム | navigation.mainNav.home | Main navigation item for the homepage, new in v1.17.0 |
| Studio | 工作室 | スタジオ | navigation.menus.apps | Sidebar menu label for the app workspace |
| Knowledge | 知识库 | ナレッジ | navigation.menus.datasets | Sidebar menu label; not to be confused with lowercase "knowledge base" in prose |
| Agents | Agents | Agents | — | Main nav item. Hard-coded in `web/app/components/main-nav/routes.ts`, so English in every locale. |
| Dify agents | Dify Agent | Dify エージェント | agent-roster.roster.tabs.dify | Tab on the Agents page for agents built in Dify |
| External agents | 外部 Agent | 外部エージェント | agent-roster.roster.tabs.external | Tab on the Agents page for connected external agents |
| Published apps | 已发布应用 | 公開済みアプリ | navigation.mainNav.publishedApps | Main nav item and the title of the page it opens, where members open the workspace's published apps. Replaced Web apps in v1.21.0 |
| Integrations | 集成 | 連携 | navigation.mainNav.integrations | Main nav label; the hub for model providers, tools, triggers, and other extensions. Renamed from "Plugins" in v1.15.0. A click path that starts from the main nav uses this label (ja 連携, not the hub header's 統合). |
| Tools | 工具 | ツール | navigation.menus.tools | Integrations hub sidebar group that holds Tool Plugin, MCP, Workflow as Tool, and Swagger API as Tool; not a main nav item |
| Skills | Skills | Skills | navigation.mainNav.skills | Main navigation label for the workspace skill library; English in all locales. The page title (`skill.skillManagement.title`) is also "Skills" in every locale since dify #41242. |
| Contacts | 联系人 | Contacts | contacts.directory.title | Main nav item and page title for the workspace contact directory used by Human Input; owners and admins only. ja-JP has no string at dify 96b1b20c76, so the UI falls back to English |

### App Detail Tabs

| English (UI) | Chinese (UI) | Japanese (UI) | i18n Key | Notes |
|:-------------|:-------------|:--------------|:---------|:------|
| Orchestrate | 编排 | オーケストレート | common.appMenus.promptEng | App configuration tab |
| Access Point | 访问入口 | アクセスポイント | common.appMenus.accessPoint | New in v1.16.2; consolidates app access configuration (web app, API, MCP server, trigger channels). Also a Publish-panel shortcut. zh was 访问点 before v1.18.0 (langgenius/dify#41025) |
| Monitoring | 监测 | 監視 | common.appMenus.overview | App metrics/overview tab |
| Monitoring | 监控 | モニタリング | agent-v-2.agentDetail.sections.monitoring | Section of the Agent detail page. Same en label as the app tab Monitoring (common.appMenus.overview), whose zh/ja are 监测/監視 |
| Monitoring | 监测 | モニタリング | agent-roster.external.overview.monitoring | An external agent's sidebar entry. zh matches the app tab (监测), ja matches the Agent section (モニタリング) |
| Logs | 日志 | ログ | agent-v-2.agentDetail.sections.logs | Section of the Agent detail page; external agents have none |
| Logs | 日志 | ログ | common.appMenus.logs | Split from "Logs & Annotations" in v1.15.0 |
| Annotations | 标注 | 注釈 | common.appMenus.annotations | Split from "Logs & Annotations" in v1.15.0 |

### Access Point Channel Cards

| English (UI) | Chinese (UI) | Japanese (UI) | i18n Key | Notes |
|:-------------|:-------------|:--------------|:---------|:------|
| Web App | Web 应用 | Web アプリ | agent-v-2.agentDetail.access.webApp.title | Web app channel card; hosts Embed Into Site, access control, Branding, and Custom Frontend |
| Backend Service API | 后端服务 API | バックエンドサービス API | agent-v-2.agentDetail.access.serviceApi.title | API channel card title on Workflow, Chatflow, and Agent apps. app-overview.overview.apiInfo.title (same text) is only the card switch's accessible label |
| API Endpoint | API Endpoint | API エンドポイント | app-overview.overview.apiInfo.accessibleAddress | Renamed from "Service API Endpoint" in v1.16.2; zh UI keeps the English label |
| API Key | API 密钥 | API キー | app-api.apiKeyModal.apiSecretKey | Key modal on the API channel card; renamed from "API Secret key" in v1.16.2. Distinct from the model provider credential option of the same name |
| MCP Server | MCP 服务 | MCP サーバー | tools.mcp.server.title | MCP channel card |
| Configure | 配置 | コンフィグ | common.operation.config | Web App card button; appears only when the published workflow's Start node has hidden inputs, and opens the dialog for pre-filling them |
| Launch | 启动 | 公開 | app-overview.overview.appInfo.launch | Submit button of that pre-fill dialog; the ja UI reads 公開 |
| Trigger | 触发器 | トリガー | navigation.settings.trigger | Trigger channel card; per-trigger toggles for published triggers |

### Log Page

| English (UI) | Chinese (UI) | Japanese (UI) | i18n Key | Notes |
|:-------------|:-------------|:--------------|:---------|:------|
| Title | 标题 | タイトル | appLog.table.header.summary | Conversation list column; auto-generated from the first message |
| End user or account | 用户或账户 | エンドユーザーまたはアカウント | appLog.table.header.endUser | Session ID for web app/API usage, account name for in-Dify usage. en was "End User or Account" before langgenius/dify#46799 |
| User Rate | 用户反馈 | ユーザーレート | appLog.table.header.userRate | End-user thumbs aggregate |
| Op. Rate | 管理员反馈 | 操作レート | appLog.table.header.adminRate | Team/operator thumbs aggregate |
| TRIGGER BY | 触发方式 | トリガー方法 | appLog.table.header.triggered_from | Workflow run list column; the en string is stored in capitals. Values WebApp 网页应用/Webhook/Schedule 定时任务/Integration 集成/Debugging 调试 |
| Test With Params | 按此参数测试 | パラメータ付きテスト | appLog.runDetail.testWithParams | Workflow run detail replay button |
| Export logs | 导出日志 | ログをエクスポート | appLog.export.title | Log page button that opens the export dialog; also the dialog's title. New with langgenius/dify#46799 |
| Export as CSV | 导出 CSV | CSV をエクスポート | appLog.export.submit | Export dialog's submit button |
| Last export | 上一次导出 | 前回のエクスポート | appLog.export.last | Export dialog section that keeps the requester's most recent export from this app |

### Knowledge Detail Tabs

| English (UI) | Chinese (UI) | Japanese (UI) | i18n Key | Notes |
|:-------------|:-------------|:--------------|:---------|:------|
| Documents | 文档 | ドキュメント | common.datasetMenus.documents | |
| API Access | 访问 API | API アクセス | common.appMenus.apiAccess | Knowledge detail tab; since v1.16.2 the app side uses the Access Point tab instead |
| MCP Connector | MCP Connector | MCP Connector | knowledge-space.agents.button | Agent knowledge base: connects a coding agent to it over MCP; stays English in the zh and ja UI |
| API Access | API 访问 | API アクセス | knowledge-space.apiAgentAccess | Agent knowledge base only: the button in its lower-left corner that shows the knowledge base's endpoint and opens API key management. The classic knowledge base tab is the row above |
| API access | API 访问 | API アクセス | knowledge-settings.settings.apiAccessLabel | Agent knowledge base settings: the switch that allows Service API calls to this knowledge base |
| Retrieval Testing | 召回测试 | 検索テスト | common.datasetMenus.hitTesting | |
| Retrieval Test | 检索测试 | 検索テスト | knowledge-space.retrievalTest.title | Agent knowledge base only: the sidebar item and its page. The classic knowledge base tab is the Retrieval Testing row above |
| Settings | 设置 | 設定 | common.datasetMenus.settings | |
| Pipeline | 流水线 | パイプライン | common.datasetMenus.pipeline | |

### Settings Panel

| English (UI) | Chinese (UI) | Japanese (UI) | i18n Key | Notes |
|:-------------|:-------------|:--------------|:---------|:------|
| My Account | 我的账户 | マイアカウント | account-settings.account.myAccount | Heading of the account page |
| Account | 账户 | アカウント | account-settings.account.account | Avatar menu item that opens the account page |
| Personal access tokens | 个人访问令牌 | 個人アクセストークン | account-settings.personalAccessToken.title | Section of the account page |
| Create token | 创建令牌 | トークンを作成 | account-settings.personalAccessToken.createButton | Personal access tokens section |
| Expiration | 有效期 | 有効期間 | account-settings.personalAccessToken.expiration | Field in the personal access token form |
| Never | 永不 | 無期限 | account-settings.personalAccessToken.never | Expiration option in that form |
| Resources | 资源 | リソース | account-settings.resourceAccessToken.resources | Scope in that form; the key sits under resourceAccessToken |
| Manage workspaces | 管理工作空间 | ワークスペースの管理 | account-settings.personalAccessToken.manageWorkspaces | Scope in that form |
| All | 全部 | すべて | account-settings.personalAccessToken.all | Scope option in that form |
| Selected | 指定项 | 選択した項目 | account-settings.personalAccessToken.selected | Scope option in that form |
| None | 无 | なし | account-settings.personalAccessToken.none | Scope option in that form |
| Authorize difyctl | 授权 difyctl | difyctl を認証 | device-flow.codeEntry.title | Title of the page where a `difyctl` sign-in is approved |
| Authorize | 授权 | 認証する | device-flow.authorize.approve | Button on that page that approves the sign-in |
| Members | 成员 | メンバー | navigation.settings.members | |
| Invited | 已邀请 | 招待済み | workspace-members.members.invited | Status of an invitee in the member list until they accept |
| Resend invitation | 重新发送邀请 | 招待を再送信 | workspace-members.members.resendInvitation | Item in an invitee's **…** menu |
| Revoke invitation | 撤回邀请 | 招待を取り消す | workspace-members.members.revokeInvitation | Item in an invitee's **…** menu, and the confirm button of the dialog it opens |
| Model Provider | 模型供应商 | モデルプロバイダー | navigation.settings.provider | Moved from Settings to Integrations hub in v1.15.0 |
| Data Source | 数据来源 | データソース | navigation.settings.dataSource | Moved from Settings to Integrations hub in v1.15.0 |
| Custom Endpoint | 自定义端点 | カスタム API | navigation.settings.customEndpoint | Renamed from "API Extension" in v1.15.0; moved from Settings to Integrations hub |
| Billing | 账单 | 請求 | navigation.settings.billing | |
| Get Education Verified | 获取教育版认证 | 教育認証を取得 | education.toVerified | Button in Billing settings to start the education discount verification flow |
| Integrations | 集成 | 統合 | navigation.settings.integrations | Hub header label, shown once the hub is open. A click path from the main nav uses navigation.mainNav.integrations (ja 連携). |
| Archived logs | 归档日志 | アーカイブされたログ | appLog.archives.title | Workspace settings entry for monthly CSV exports of archived workflow run logs (Cloud, owner/admin, paid plans) |
| Prepare download | 准备下载 | ダウンロードを準備 | appLog.archives.action.prepareDownload | Button on the Archived logs page; turns into Preparing (准备中/準備中), then Download |
| Workspace settings | 工作空间设置 | ワークスペース設定 | navigation.mainNav.workspace.settings | Entry in the workspace menu, which opens from the workspace name at the top of the main nav. Opens the Settings dialog on Billing when the workspace has a billing plan, otherwise on Members |
| Settings | 设置 | 設定 | navigation.settings.settings | Title of the workspace settings dialog (Members, Billing, Preferences, and the rest). Several other keys also read Settings; use this one for the dialog |
| Default Models | 默认模型设置 | システムモデル設定 | model-provider.modelProvider.systemModelSettings | Model Provider page button that opens the default model settings. Renamed from "Default Model Settings" in v1.15.0 in en only; zh and ja keep their older strings, and docs follow them. The dialog it opens is titled Default Model Settings / 默认模型设置 / デフォルトモデル設定 (model-provider.modelProvider.systemModelSettingsTitle). |
| System Reasoning Model | 系统推理模型 | システム推論モデル | model-provider.modelProvider.systemReasoningModel.key | |
| Embedding Model | Embedding 模型 | 埋め込みモデル | model-provider.modelProvider.embeddingModel.key | |
| Rerank Model | Rerank 模型 | Rerank モデル | model-provider.modelProvider.rerankModel.key | Default Models entry; also the rerank option in the Retrieval Setting popover |
| Speech-to-Text Model | 语音转文本模型 | 音声からテキストへの変換モデル | model-provider.modelProvider.speechToTextModel.key | |
| Text-to-Speech Model | 文本转语音模型 | テキストから音声への変換モデル | model-provider.modelProvider.ttsModel.key | |
| Load balancing | 负载均衡 | 負荷分散 | model-provider.modelProvider.loadBalancing | Lowercase b, as stored. |
| AI credits | AI 消息额度 | AI クレジット | model-provider.modelProvider.card.aiCreditsOption | Renamed from "Message Credits" in v1.13.1. Lowercase c, as the UI renders it; the section header is the all-caps `model-provider.modelProvider.quotaLabel`. |
| Usage Priority | 使用优先级 | 使用優先順位 | model-provider.modelProvider.card.usagePriority | New in v1.13.1. Determines fallback order between API Key and AI credits. Cloud only, for providers that AI credits cover; it sits in the popover the provider card's button opens |
| API Key | API Key | API キー | model-provider.modelProvider.card.apiKeyOption | New in v1.13.1. Model provider credential option alongside AI credits. |
| Add API Key | 添加 API 密钥 | API キーを追加 | model-provider.modelProvider.auth.addApiKey | Model provider card button until the provider has a key, then **Configure**. The popover it opens holds a second **Add API Key** that opens the key form. Data sources and tool plugins use plugin.auth.common.addApiKey |
| Channels | 渠道 | チャネル | contacts.imPlatform.title | Settings tab where owners and admins connect the workspace's IM for Human Input requests |

### Integrations Hub

| English (UI) | Chinese (UI) | Japanese (UI) | i18n Key | Notes |
|:-------------|:-------------|:--------------|:---------|:------|
| Tool Plugin | 工具插件 | ツールプラグイン | navigation.toolsPage.toolPlugin | Hub sidebar item under **Tools**, and that page's title |
| Trigger | 触发器 | トリガー | plugin.categorySingle.trigger | Hub sidebar item and page title. The Access Point channel card of the same name is navigation.settings.trigger |
| Agent Strategy | Agent 策略 | エージェント戦略 | plugin.categorySingle.agent | Hub sidebar item and page title |
| Extension | 扩展 | 拡張 | plugin.categorySingle.extension | Hub sidebar item and page title. The install-success message names this page with navigation.settings.extension, whose ja value is 拡張機能 |
| Marketplace | Marketplace | マーケットプレイス | plugin.source.marketplace | Install source in the hub's **Install** menu; the zh UI keeps the English word |
| Local Package File | 本地集成包 | ローカルパッケージファイル | plugin.source.local | Install source for a `.difypkg` file |
| Permissions | 权限 | 権限 | plugin.privilege.permissions | Button at the bottom of the hub sidebar, and the title of the panel it opens. Shown only to members who can change integration permissions |
| Who can install and manage? | 谁可以安装和管理？ | 誰がインストールおよび管理できますか？ | plugin.privilege.quickWhoCanInstall | Setting in the Permissions panel |
| Who can debug? | 谁可以调试？ | 誰がデバッグできますか？ | plugin.privilege.quickWhoCanDebug | Setting in the Permissions panel |
| Everyone | 所有人 | みんな | plugin.privilege.everyone | Permissions option. REVIEW: ja みんな is casual for a settings option |
| Admins | 管理员 | 管理者 | plugin.privilege.admins | Permissions option |
| No one | 无人 | 誰もいない | plugin.privilege.noone | Permissions option. REVIEW: ja 誰もいない reads "nobody is there", not "nobody is allowed" |
| Debugging | 调试 | デバッグ | plugin.debugInfo.title | Hub sidebar button above **Permissions**, for remote debugging; shown only to members who can debug |
| Auto-update | 自动更新 | 自動更新 | plugin.autoUpdate.autoUpdate | Header button on Tool Plugin, Trigger, Agent Strategy, Extension, Model Provider, and Data Source, for members who can set integration preferences; its badge shows the current strategy. Also the strategy field label in Auto-update Settings |
| Auto-update Settings | 自动更新设置 | 自動更新設定 | plugin.autoUpdate.autoUpdateSettings | Dialog opened by **Auto-update** |
| Disabled | 禁用 | 無効 | plugin.autoUpdate.strategy.disabled.name | Auto-update strategy option; not the document status Disabled (已禁用) |
| Fix only | 仅修复 | 修正のみ | plugin.autoUpdate.strategy.fixOnly.name | Auto-update strategy option: patch versions only |
| Latest | 最新 | 最新 | plugin.autoUpdate.strategy.latest.name | Auto-update strategy option |
| Update time | 更新时间 | 更新時刻 | plugin.autoUpdate.updateTime | Shown unless the strategy is Disabled |
| Scope | 范围 | 範囲 | plugin.autoUpdate.scope | Shown unless the strategy is Disabled |
| All | 全部 | すべて | plugin.autoUpdate.scopeMode.all | Scope option |
| Exclude selected | 排除选定 | 選択したものを除外する | plugin.autoUpdate.scopeMode.exclude | Scope option |
| Only selected | 仅选定 | 選択されたもののみ | plugin.autoUpdate.upgradeMode.partial | Scope option; the key sits under upgradeMode, not scopeMode |
| Endpoints | API 端点 | エンドポイント | plugin.detailPanel.endpoints | Section of an integration's detail panel, shown when the integration declares endpoints. The en UI renders ENDPOINTS |
| Add API key | 添加 API 密钥 | APIキーを追加 | plugin.auth.common.addApiKey | Credential button for data sources (**Configure** menu) and for tool plugins that also offer OAuth. Lowercase k, as stored. Model providers use model-provider.modelProvider.auth.addApiKey (Add API Key) |
| File Security Scan | 文件安全扫描 | ファイルセキュリティスキャン | file-scan.settings.title | Integrations hub entry and page where a workspace connects malware scanners. Shown only when the deployment sets `FILE_SCAN_ENABLED` |
| Add scanner | 添加扫描服务 | スキャナーを追加 | file-scan.scanner.add | Button on the File Security Scan page |
| Custom Endpoint | 自定义端点 | カスタム API | file-scan.type.customEndpoint | Scanner type in the Add scanner dialog. Same label as the hub's Custom Endpoint section (navigation.settings.customEndpoint), which holds API-based extensions; the two are unrelated |
| Endpoint URL | 端点 URL | エンドポイント URL | file-scan.dialog.endpointUrl | Field of a Custom Endpoint scanner |
| Test | 测试 | テスト | file-scan.scanner.test | Re-runs a scanner's connection check |
| Error | 异常 | エラー | file-scan.scanner.status.error | A scanner's status after a failed check or rejected credentials. Not a document's Error status |

### Channels

| English (UI) | Chinese (UI) | Japanese (UI) | i18n Key | Notes |
|:-------------|:-------------|:--------------|:---------|:------|
| Connect | 连接 | 接続 | contacts.imPlatform.action.connect | Button on an IM's card in **Channels**, and the connect dialog's submit button for IMs without callbacks |
| Replace | 替换 | 交換する | contacts.imPlatform.action.replace | Button on another IM's card when one is already connected |
| Sync now | 立即同步 | 今すぐ同期 | contacts.imPlatform.action.syncNow | Reads the IM's member directory and binds members by email |
| View details | 查看详情 | 詳細を見る | contacts.imPlatform.action.viewDetails | Opens the last sync's results |
| Test connection | 测试连接 | 接続をテスト | contacts.imPlatform.action.testConnection | Button in the IM connect dialog |
| App credentials | 应用凭据 | アプリの認証情報 | contacts.imPlatform.bindingDialog.credentialsStep | First step of the connect dialog for IMs with callbacks |
| Configure callbacks | 配置回调 | コールバックを設定 | contacts.imPlatform.bindingDialog.callbackStep | Second step of the connect dialog for IMs with callbacks |
| Callback URL | 回调 URL | コールバック URL | contacts.imPlatform.bindingDialog.callback | Address the IM app sends button clicks to |
| Save and continue | 保存并继续 | 保存して続行 | contacts.imPlatform.bindingDialog.saveAndContinue | Button that saves the credentials step |
| Added | 新增 | 追加済み | contacts.imPlatform.details.filter.added | Sync result tab |
| Not matched | 未匹配 | 一致なし | contacts.imPlatform.details.filter.not_matched | Sync result tab |
| Failed | 失败 | 失敗 | contacts.imPlatform.details.filter.failed | Sync result tab |
| Removed | 已移除 | 削除済み | contacts.imPlatform.details.filter.removed | Sync result tab |
| Skipped | 已跳过 | スキップ | contacts.imPlatform.details.filter.skipped | Sync result tab |

### Billing

| English (UI) | Chinese (UI) | Japanese (UI) | i18n Key | Notes |
|:-------------|:-------------|:--------------|:---------|:------|
| Sandbox | Sandbox | Sandbox | billing.plans.sandbox.name | Free tier plan name; kept English in all locales. External materials may call this "Free" |
| Professional | Professional | Professional | billing.plans.professional.name | Paid tier; kept English in all locales |
| Team | Team | Team | billing.plans.team.name | Paid tier; kept English in all locales |
| Upgrade | 升级 | アップグレード | billing.upgradeBtn.encourageShort | Short variant; "Upgrade Now" is the full label (`encourage` key) |
| Knowledge Data Storage | 知识库数据存储空间 | ナレッジベースのデータストレージ | billing.usagePage.vectorSpace | Usage row in **Settings** > **Billing**; consumed by High Quality-indexed documents |

### App Type Selectors

| English (UI) | Chinese (UI) | Japanese (UI) | i18n Key | Notes |
|:-------------|:-------------|:--------------|:---------|:------|
| Chatbot | 聊天助手 | チャットボット | app.typeSelector.chatbot | App type filter |
| Chatflow | Chatflow | チャットフロー | app.typeSelector.advanced | App type filter |
| Completion | 文本生成 | テキスト生成 | app.typeSelector.completion | App type filter |

### App Actions

| English (UI) | Chinese (UI) | Japanese (UI) | i18n Key | Notes |
|:-------------|:-------------|:--------------|:---------|:------|
| Duplicate | 复制 | 複製 | app.duplicate | |
| Export App | 导出应用 | アプリをエクスポート | app.exportApp | Studio app menus and workflow version history |
| Export Agent | 导出 Agent | エージェントをエクスポート | agent-v-2.exportAgent | Agent card menu, agent detail menu, and agent version history |
| Import App | 导入应用 | アプリをインポート | app.importApp | Under **Create** in Studio and Agents, and in a Workflow or Chatflow's app menu |
| Export secret values | 导出 secret 值 | シークレット値を含む | workflow.env.export.checkbox | Export dialog checkbox, shown when a Workflow or Chatflow has Secret-type environment variables |
| App package | 应用包 | アプリパッケージ | app.appPackage | File type in the Import App dialog; prose writes lowercase "app package" for the `.ifpkg` file |
| Create from Blank | 创建空白应用 | 最初から作成 | app.newApp.startFromBlank | |
| Create from Template | 从应用模板创建 | テンプレートから作成 | app.newApp.startFromTemplate | |
| Details | 详情 | 詳細 | explore.appCard.try | Template card button that opens a template's details, despite the key name |
| Try it | 试用 | お試し | explore.tryApp.tabHeader.try | Tab in a template's details where you chat with it before creating from it |
| Tracing | 追踪 | 追跡 | app.tracing.tracing | LLMOps tracing feature |
| Agent data capture | Agent 数据采集 | Agent データ収集 | app.tracing.captureTitle | Tracing settings group, shown when Agent tracing is enabled |
| Capture content | 采集内容 | 内容を収集 | app.tracing.captureContent | |
| Capture Agent internals | 采集 Agent 内部过程 | Agent の内部処理を収集 | app.tracing.captureAgent | |
| Tracing app performance | 追踪应用性能 | アプリのパフォーマンスの追跡 | app.tracing.title | Button on a Monitoring page that opens the tracing settings |
| Authorize App content capture | 授权 App 正文采集 | App のコンテンツ収集を許可 | app.tracing.appContentAuthorization | Top of a Workflow or Chatflow's tracing settings; also lets the external agents the app calls send their inputs and outputs |
| Branding | 品牌设置 | ブランディング | app-overview.overview.appInfo.settings.title | Publish-panel action opening the client-side web app settings (name, description, language, copyright, privacy policy, custom disclaimer) |
| Custom Frontend | 自定义前端 | カスタムフロントエンド | app-overview.overview.appInfo.customize.title | Publish-panel action, sibling to Branding; covers forking the web client or calling the API directly |

### Web App Access Levels

| English (UI) | Chinese (UI) | Japanese (UI) | i18n Key | Notes |
|:-------------|:-------------|:--------------|:---------|:------|
| Web App Access Control | Web 应用访问权限 | アクセス権限 | app.accessControlDialog.title | Dialog title, bold UI references only. Opened by clicking the current access level on the Web App card. The Japanese value is shared with `permission.accessRule.accessPermission`. Keep descriptive wording in prose about web app access control. |
| Anyone with the link | 任何人 | リンクを知っているすべてのユーザー | app.accessControlDialog.accessItems.anyone | |
| Authenticated external users | 经认证的外部用户 | 認証済みの外部ユーザー | app.accessControlDialog.accessItems.external | |
| All members within the platform | 平台内所有成员 | プラットフォーム内の全メンバー | app.accessControlDialog.accessItems.organization | |
| Specific members within the platform | 平台内指定成员 | 特定のプラットフォーム内メンバー | app.accessControlDialog.accessItems.specific | Default for new apps |

### Web App Interface

| English (UI) | Chinese (UI) | Japanese (UI) | i18n Key | Notes |
|:-------------|:-------------|:--------------|:---------|:------|
| Run Batch | 批量运行 | 一括実行 | share.generation.tabs.batch | Web app tab in Workflow and Completion apps |
| Saved | 已保存 | 保存済み | share.generation.tabs.saved | Web app tab in Workflow and Completion apps |
| More like this | 更多类似的 | これに似たもの | app-debug.feature.moreLikeThis.title | Feature toggle in app settings; button on web app results |
| Connect | 连接 | 接続 | share.connections.setup.connect | Button on a web app's connection screen (App user authorization) |
| Connections | 连接 | 接続 | share.connections.configure.title | Web app header button that opens the connection dialog |
| My apps | 我的应用 | マイアプリ | app.endUser.myApps | Link that signed-in users see in a web app; opens their portal of apps and connections |
| Connections | 连接 | 接続 | app.endUser.connections | Portal nav item and page where signed-in users review and remove their connections; distinct from the web app header button above |
| Add API Key | 添加 API Key | API キーを追加 | share.connections.setup.addApiKey | Button on a web app's connection screen; distinct from plugin.auth.addApi |

### Workflow Node Names

| English (UI) | Chinese (UI) | Japanese (UI) | i18n Key | Notes |
|:-------------|:-------------|:--------------|:---------|:------|
| User Input | 用户输入 | ユーザー入力 | workflow.blocks.start | Start node display name |
| LLM | LLM | LLM | workflow.blocks.llm | |
| Knowledge Retrieval | 知识检索 | 知識検索 | workflow.blocks.knowledge-retrieval | |
| Agent Knowledge Retrieval | Agent 知识检索 | Agent ナレッジ検索 | workflow.blocks.knowledge-retrieval-v2 | Node that searches agent knowledge bases |
| IF/ELSE | 条件分支 | IF/ELSE | workflow.blocks.if-else | |
| Code | 代码执行 | コード実行 | workflow.blocks.code | |
| Template | 模板转换 | テンプレート | workflow.blocks.template-transform | Jinja template transform node |
| Question Classifier | 问题分类器 | 質問分類器 | workflow.blocks.question-classifier | |
| HTTP Request | HTTP 请求 | HTTP リクエスト | workflow.blocks.http-request | |
| Variable Aggregator | 变量聚合器 | 変数集約器 | workflow.blocks.variable-aggregator | |
| Variable Assigner | 变量赋值 | 変数代入 | workflow.blocks.assigner | |
| Iteration | 迭代 | イテレーション | workflow.blocks.iteration | |
| Loop | 循环 | ループ | workflow.blocks.loop | |
| Parameter Extractor | 参数提取器 | パラメータ抽出 | workflow.blocks.parameter-extractor | |
| Doc Extractor | 文档提取器 | テキスト抽出 | workflow.blocks.document-extractor | |
| List Operator | 列表操作 | リスト処理 | workflow.blocks.list-operator | |
| Output | 输出 | 出力 | workflow.blocks.end | End/output node |
| Answer | 直接回复 | 回答 | workflow.blocks.answer | |
| Human Input | 人工介入 | 人間の入力 | workflow.blocks.human-input | |
| Webhook Trigger | Webhook 触发器 | Webhook トリガー | workflow.blocks.trigger-webhook | |
| Schedule Trigger | 定时触发器 | スケジュールトリガー | workflow.blocks.trigger-schedule | |
| Integration Trigger | 集成触发器 | インテグレーショントリガー | workflow.blocks.trigger-plugin | Renamed from "Plugin Trigger" in v1.15.0; internal id unchanged |
| Knowledge Base | 知识库 | ナレッジベース | workflow.blocks.knowledge-index | Knowledge index node. The Knowledge Retrieval node's field of the same name is workflow.nodes.knowledgeRetrieval.knowledge |

### Knowledge Pipeline Tool Names

For these plugin-provided labels, verify the tool schema instead of a core i18n key. The schemas below are in `langgenius/dify-official-plugins`; check the installed plugin version. Japanese falls back to English when the schema has no `ja_JP` label. Use the displayed name for a specific node; general prose follows the chunk, chunking, and chunker terms above.

| English (UI) | Chinese (UI) | Japanese (UI) | Tool Schema | Notes |
|:-------------|:-------------|:--------------|:------------|:------|
| General Chunker | 通用文本分块 | General Chunker | `tools/general_chunk/tools/general.yaml`, `identity.label` | Plugin node name; Japanese uses the English fallback. |
| Parent-child Chunker | 父子文本分块 | Parent-child Chunker | `tools/parent_child_chunk/tools/parent_child_chunk.yaml`, `identity.label` | Plugin node name; Japanese uses the English fallback. |

### Workflow Controls

| English (UI) | Chinese (UI) | Japanese (UI) | i18n Key | Notes |
|:-------------|:-------------|:--------------|:---------|:------|
| Publish | 发布 | 公開する | workflow.common.publish | |
| Publish Update | 发布更新 | 更新を公開 | workflow.common.publishUpdate | Publish-panel button when a published version exists |
| Published | 已发布 | 公開済み | workflow.common.published | Status label |
| Unpublished | 未发布 | 未公開 | workflow.common.unpublished | Status label |
| Not published yet | 尚未发布 | まだ公開されていません | workflow.common.notPublishedYet | Publish-panel status; new panel design in v1.16.2 |
| Unpublished changes | 有未发布的更改 | 未公開の変更 | agent-v-2.agentDetail.configure.publishBar.unpublishedChanges | Agent publish bar status; the Workflow and Chatflow publish panel no longer shows this label |
| Up to date | 已是最新 | 最新です | workflow.common.upToDate | Publish-panel status |
| Open web app | 打开 Web 应用 | Web アプリを開く | workflow.common.openWebApp | Publish-panel action; replaced "Run App" in v1.16.2 |
| Preview | 预览 | プレビュー | workflow.common.debugAndPreview | Debug & preview button |
| Test Run | 测试运行 | テスト実行 | workflow.common.run | |
| Add Node | 添加节点 | ブロックを追加 | workflow.common.addBlock | Canvas control that opens the node picker; the ja UI says ブロック, not ノード |
| Features | 功能 | 機能 | workflow.common.features | Panel for web app features |
| Version History | 版本历史 | バージョン履歴 | workflow.common.versionHistory | |
| Workflow as Tool | 工作流作为工具 | ワークフローをツールとして利用 | navigation.common.workflowAsTool | Publish-menu action that turns a Workflow into a tool |
| Needs Setup | 需要进行配置 | 設定が必要 | workflow.common.configureRequired | Workflow as Tool badge before first configuration; renamed from "Configure Required" in v1.16.2 |
| Ready | 已就绪 | 準備完了 | workflow.common.workflowAsToolReady | Workflow as Tool status |
| Update Needed | 需要更新 | 更新が必要 | workflow.common.workflowAsToolUpdateNeeded | Workflow as Tool status; the workflow changed after the tool was configured |
| Reconfigure | 重新配置 | 再設定 | workflow.common.workflowAsToolReconfigure | Workflow as Tool action to apply workflow changes |
| Embed Into Site | 嵌入网站 | サイトに埋め込む | deployments.studio.accessPoint.embedIntoSite | Access Point Web App card; not shown for Workflow or Completion apps. The Agent card uses agent-v-2.agentDetail.access.webApp.actions.embedIntoSite (same text) |
| Conversation Variables | 会话变量 | 会話変数 | workflow.chatVariable.panelTitle | Panel label |
| Environment Variables | 环境变量 | 環境変数 | workflow.env.envPanelTitle | Panel label |
| System Variables | 系统变量 | システム変数 | workflow.globalVar.title | Panel label |
| Error Handling | 异常处理 | 例外処理 | workflow.nodes.common.errorHandle.title | Node panel setting on nodes that support it |
| Fail Branch | 异常分支 | 例外分岐 | workflow.nodes.common.errorHandle.failBranch.title | Error Handling option; also labels the branch on the node |
| Default Value | 默认值 | デフォルト値 | workflow.nodes.common.errorHandle.defaultValue.title | Error Handling option |
| None | 无 | 処理なし | workflow.nodes.common.errorHandle.none.title | Error Handling option; the default |
| Output Variables | 输出变量 | 出力変数 | workflow.nodes.common.outputVars | Collapsible section of a node panel |

### Collaboration

| English (UI) | Chinese (UI) | Japanese (UI) | i18n Key | Notes |
|:-------------|:-------------|:--------------|:---------|:------|
| Add Comment | 添加评论 | コメントを追加 | workflow-comments.comments.actions.addComment | Right-click menu item on canvas |
| Edit comment | 编辑评论 | コメントを編集 | workflow-comments.comments.actions.editComment | REVIEW: EN uses lowercase "comment" unlike sibling actions |
| Comment Mode | 评论模式 | コメントモード | workflow.common.commentMode | Entered by pressing `C` on the canvas |

### Variable Config

| English (UI) | Chinese (UI) | Japanese (UI) | i18n Key | Notes |
|:-------------|:-------------|:--------------|:---------|:------|
| Short Text | 文本 | 短文 | app-debug.variableConfig.string | Variable type |
| Paragraph | 段落 | 段落 | app-debug.variableConfig.paragraph | Variable type |
| Select | 下拉选项 | 選択 | app-debug.variableConfig.select | Variable type |
| Number | 数字 | 数値 | app-debug.variableConfig.number | Variable type |
| Checkbox | 复选框 | チェックボックス | app-debug.variableConfig.checkbox | Variable type |
| Single File | 单文件 | 単一ファイル | app-debug.variableConfig.single-file | Variable type; one file upload |
| File List | 文件列表 | ファイルリスト | app-debug.variableConfig.multi-files | Variable type; multiple file uploads |
| API-based Variable | 基于 API 的变量 | API ベースの変数 | app-debug.variableConfig.apiBasedVar | Variable type |
| Label Name | 显示名称 | ラベル名 | app-debug.variableConfig.labelName | Display name field for variables |
| Query variable | 查询变量 | クエリ変数 | app-debug.feature.dataSet.queryVariable.title | Text Generator only, once a knowledge base is attached: the input variable used as the retrieval query |

### Prompt Generation

| English (UI) | Chinese (UI) | Japanese (UI) | i18n Key | Notes |
|:-------------|:-------------|:--------------|:---------|:------|
| Generate | 生成 | 生成 | app-generation.generate.generate | AI prompt generation button |
| Ideal Output | 理想输出 | 理想的な出力 | app-generation.generate.idealOutput | Example output for prompt generation |

### Vision & File Upload

| English (UI) | Chinese (UI) | Japanese (UI) | i18n Key | Notes |
|:-------------|:-------------|:--------------|:---------|:------|
| Vision | 视觉 | ビジョン | file-upload.vision.name | File type toggle |
| Audio | 音频 | 音声 | file-upload.feature.audioUpload.title | File type toggle |
| Document | 文档 | ドキュメント | file-upload.feature.documentUpload.title | File type toggle |
| Settings | 设置 | 設定 | app-debug.voice.settings | Vision settings button (the key sits under `voice`); opens a popover titled Vision Settings (file-upload.vision.visionSettings.title) |
| Resolution | 分辨率 | 解像度 | file-upload.vision.visionSettings.resolution | Image detail level |
| High | 高 | 高 | file-upload.vision.visionSettings.high | Resolution option |
| Low | 低 | 低 | file-upload.vision.visionSettings.low | Resolution option |
| Upload Method | 上传方式 | アップロード方法 | file-upload.vision.visionSettings.uploadMethod | |
| Upload Limit | 上传数量限制 | アップロード制限 | file-upload.vision.visionSettings.uploadLimit | |
| Support File Types | 支持的文件类型 | サポートされたファイルタイプ | app-debug.variableConfig.file.supportFileTypes | File input settings in a workflow |
| Upload File Types | 上传文件类型 | アップロードされたファイルのタイプ | app-debug.variableConfig.uploadFileTypes | |
| Local Upload | 本地上传 | ローカル アップロード | app-debug.variableConfig.localUpload | Upload method option |

### Debug Controls

| English (UI) | Chinese (UI) | Japanese (UI) | i18n Key | Notes |
|:-------------|:-------------|:--------------|:---------|:------|
| Debug as Multiple Models | 多个模型进行调试 | 複数モデルでデバッグ | app-debug.debugAsMultipleModel | |
| Function Calling | Function Calling | 関数呼び出し | app-debug.agent.agentModeType.functionCall | Agent mode; ZH keeps English |
| ReAct | ReAct | ReAct | app-debug.agent.agentModeType.ReACT | Agent mode |
| Agent Settings | Agent 设置 | エージェント設定 | app-debug.agent.setting.name | |
| TRACING | 追踪 | 実行追跡 | run-log.tracing | Run detail tab, and the button on a Tool node that called a workflow tool; ja differs from Tracing (app.tracing.tracing) |
| RESULT | 结果 | 結果 | run-log.result | Run panel tab. Stored uppercase; the Test agent panel's tab is Result (`agent-roster.external.overview.testRun.result`) |
| Start Run | 开始运行 | 実行開始 | workflow.singleRun.startRun | Button in the Test Run inputs panel |
| Restart | 重新开始 | リフレッシュ | common.operation.refresh | Icon button in Chatflow Preview that starts a new conversation; the text shows only as its tooltip. ja reads リフレッシュ |

### Agent Node Config

| English (UI) | Chinese (UI) | Japanese (UI) | i18n Key | Notes |
|:-------------|:-------------|:--------------|:---------|:------|
| Agentic Strategy | Agent 策略 | エージェンティック戦略 | workflow-agent.nodes.agent.strategy.label | |
| Agent task | Agent 任务 | Agent タスク | workflow-agent.nodes.agent.task.label | New Agent surface |
| Edit in Agents | 在 Agents 中编辑 | Agents で編集 | workflow-agent.nodes.agent.roster.editInConsole | New Agent roster action |
| Make a copy | 创建副本 | コピーを作成 | workflow-agent.nodes.agent.roster.makeCopy | New Agent roster action |
| New output | 新建输出 | 新しい出力 | workflow-agent.nodes.agent.outputVars.newOutput | New Agent surface |
| Start from Scratch | 从空白开始 | ゼロから始める | agent-roster.roster.nodeSelector.startFromScratch | Agent node selector option |
| Output Routes | 输出路由 | 出力ルート | workflow.nodes.agent.outputRoutes.title | New Agent surface |
| Insert | 插入 | 挿入 | workflow-agent.nodes.agent.task.insert | Button in Agent task that inserts a variable |
| Continue agent session | 延续 Agent 会话 | Agent のセッションを継続 | workflow-agent.nodes.agent.sessionContinuity.title | Below Agent task in a Chatflow |
| Required | 必填 | 必須 | workflow-agent.nodes.agent.outputVars.requiredLabel | Output variable setting |
| Show advanced options | 显示高级选项 | 詳細オプションを表示 | workflow-agent.nodes.agent.outputVars.showAdvancedOptions | Output variable editor |
| Default | 默认值 | 既定値 | workflow-agent.nodes.agent.outputVars.defaultValueLabel | Output variable setting, under Show advanced options |
| Save to Agents | 保存到 Agents | Agents に保存 | agent-roster.roster.saveToRoster | Menu item that saves a one-time agent to Agents |

### Tool Node Authorization

| English (UI) | Chinese (UI) | Japanese (UI) | i18n Key | Notes |
|:-------------|:-------------|:--------------|:---------|:------|
| Settings | 设置 | 設定 | workflow-debug.debug.settingsTab | Node panel tab that holds the Authorization section |
| Authorization | 凭据 | 認証 | plugin.auth.authorization | Tool node section with the Workspace / App user / Reuse from node tabs; the zh UI says 凭据, not 授权 |
| Workspace | 工作空间 | ワークスペース | plugin.auth.workspaceAuth | Authorization tab: one workspace credential for everyone who runs the app |
| App user | 应用用户 | アプリユーザー | plugin.auth.appUserAuth | Authorization tab: each web app user's own account |
| Reuse from node | 从节点复用 | ノードから再利用 | plugin.auth.reuseFromNode | Authorization tab: the same account as another Tool node |
| Workspace Default | 工作区默认 | ワークスペースのデフォルト | plugin.auth.workspaceDefault | Credential picker option that follows the integration's default credential. REVIEW: the zh UI writes 工作区, not 工作空间 |
| Who can use | 谁可以使用 | 誰が使えるのか | plugin.auth.whoCanUse | Credential visibility setting. REVIEW: the ja UI is a question |
| Only me | 只有我 | 自分のみ | dataset-settings.form.permissionsOnlyMe | Who can use option for tool credentials; key shared with knowledge base permissions |
| All team members | 所有团队成员 | すべてのチームメンバー | dataset-settings.form.permissionsAllMember | Who can use option for tool credentials; key shared with knowledge base permissions |
| Authorize with OAuth | 通过 OAuth 授权 | OAuth で認証 | plugin.auth.appUser.oauth | App user connection method checkbox |
| API key | API 密钥 | APIキー | plugin.auth.connection.apiKey | App user connection method checkbox; not the Add API Key buttons |
| Test run connection | 测试运行连接 | テスト実行用の接続 | plugin.auth.appUser.testConnection | |
| Connection description | 连接说明 | 接続の説明 | plugin.auth.appUser.connectionDescription | |
| Configure OAuth Client | 配置 OAuth 客户端 | OAuth クライアントを設定 | plugin.auth.common.configureClient | |
| Add OAuth | 添加 OAuth | OAuthを追加する | plugin.auth.addOAuth | Button in the workspace credential picker. REVIEW: the ja UI is a request form |
| Save only | 仅保存 | 保存のみ | plugin.auth.saveOnly | OAuth client settings dialog button |
| Save and Authorize | 保存并授权 | 保存と承認 | plugin.auth.saveAndAuth | OAuth client settings dialog button |

### Human Input Node Config

| English (UI) | Chinese (UI) | Japanese (UI) | i18n Key | Notes |
|:-------------|:-------------|:--------------|:---------|:------|
| Recipients | 收件人 | 受信者 | workflow.nodes.humanInputV2.recipients.title | New Human Input node panel section |
| Initiator | 发起人 | 開始者 | workflow.nodes.humanInputV2.recipients.type.initiator | Recipient option for the person who started the run |
| Message template | 消息模板 | メッセージテンプレート | workflow.nodes.humanInputV2.template.title | New Human Input node panel section |
| Insert Request URL | 插入请求 URL | リクエスト URL を挿入 | workflow.nodes.humanInputV2.template.insertRequestURL | Button in the message template body |
| Test message | 测试消息 | メッセージをテスト | workflow.nodes.humanInputV2.template.test | Button in Message template; opens the test area |
| Test channel | 测试渠道 | テストチャネル | workflow.nodes.humanInputV2.template.testChannel | Channel picker in the Test message area |
| Save and test | 保存并测试 | 保存してテスト | workflow.nodes.humanInputV2.template.saveAndTest | Button that sends the test message |
| Debug Mode | 调试模式 | デバッグモード | workflow.nodes.humanInputV2.debug.title | New Human Input node switch; the old node's email Debug Mode is a different key |
| Migrate now | 立即迁移 | 今すぐ移行 | workflow.nodes.humanInputMigration.action.migrateNow | Banner and block-selector action that converts old Human Input nodes |
| Form Content | 表单内容 | フォームコンテンツ | workflow-human-input.nodes.humanInput.formContent.title | Human Input node panel section (old and new node) |
| Save Response As | 保存响应为 | レスポンスを次の名前で保存 | workflow-human-input.nodes.humanInput.insertInputField.saveResponseAs | Field name box in the Insert Input Field dialog |
| Pre-populate Field | 预填充字段 | フィールドを事前入力 | workflow-human-input.nodes.humanInput.insertInputField.prePopulateField | Default-value box in the Insert Input Field dialog; prose may say "pre-fill" |
| User Actions | 用户操作 | ユーザーアクション | workflow-human-input.nodes.humanInput.userActions.title | Human Input node panel section for the buttons |

### Loop Node Config

| English (UI) | Chinese (UI) | Japanese (UI) | i18n Key | Notes |
|:-------------|:-------------|:--------------|:---------|:------|
| Loop Variables | 循环变量 | ループ変数 | workflow-logic.nodes.loop.loopVariables | Variables that carry over from one round to the next |
| Loop Termination Condition | 循环终止条件 | ループ終了条件 | workflow-logic.nodes.loop.breakCondition | |
| Maximum Loop Count | 最大循环次数 | 最大ループ回数 | workflow-logic.nodes.loop.loopMaxCount | |

### Agent Configure

| English (UI) | Chinese (UI) | Japanese (UI) | i18n Key | Notes |
|:-------------|:-------------|:--------------|:---------|:------|
| Build mode | 构建模式 | ビルドモード | agent-v-2.agentDetail.configure.buildDraft.modeBadge | |
| Build draft | Build 草稿 | ビルドドラフト | agent-v-2.agentDetail.configure.buildDraft.title | |
| Build | 构建 | ビルド | agent-v-2.agentDetail.configure.rightPanel.build | Configure's right-panel tab for the build chat, beside **Preview** |
| Preview | 预览 | プレビュー | agent-v-2.agentDetail.configure.rightPanel.preview | Configure's right-panel tab beside **Build**. The workflow's Preview button is workflow.common.debugAndPreview, with the same text |
| File system | 文件系统 | ファイルシステム | agent-v-2.agentDetail.configure.workingDirectory.fileSystem | Top-right entry in Configure |
| Persistent | 长期 | 永続ファイル | agent-v-2.agentDetail.configure.workingDirectory.persistentFiles | File system tab; zh docs prose writes **长期** 文件, with 文件 outside the bold |
| Temporary | 临时 | 一時ファイル | agent-v-2.agentDetail.configure.workingDirectory.temporaryFiles | File system tab; zh docs prose writes **临时** 文件, with 文件 outside the bold |
| Legacy Agent | 旧版 Agent | レガシー Agent | app-debug.legacyAgentBadge.label | Deprecation badge on the classic Agent app type |
| Start fresh | 开启新对话 | 新しく始める | agent-v-2.agentDetail.configure.preview.restart | Clears the current build or preview chat |
| Chat Features | Chat 功能 | チャット機能 | agent-v-2.agentDetail.configure.chatFeatures.title | Panel for the Agent's chat features. The Workflow and Chatflow panel is **Features** (workflow.common.features, 功能) |
| Show thinking | 显示思考过程 | 思考過程を表示 | app-debug.feature.showThoughts.title | Toggle in **Chat Features** |
| Thinking | 思考过程 | 思考中 | agent-v-2.agentDetail.configure.answer.thinking | Collapsible section of an Agent reply; its title adds how long the agent worked |
| Ran commands | 已运行命令 | コマンドを実行しました | agent-v-2.agentDetail.configure.answer.activity.ranCommands | Step in an Agent reply once its commands finish; open it for the commands and their output |
| Knowledge Retrieval | 知识检索 | ナレッジ検索 | agent-v-2.agentDetail.configure.knowledgeRetrieval.label | Configure section, and its entry in the prompt's `/` menu; renamed from "Agent Knowledge Base" in 1.19.0. ja uses ナレッジ検索 here but 知識検索 for the workflow node |
| Add knowledge retrieval | 添加知识检索 | ナレッジ検索を追加 | agent-v-2.agentDetail.configure.knowledgeRetrieval.add | Footer button in the Knowledge Retrieval view of the prompt's `/` menu. The Configure section's own button shows **Add** (common.operation.add) |
| Classic | 经典 | 従来型 | knowledge-space.view.classic | Heading over the classic knowledge bases in the Knowledge Retrieval dialog, shown when agent knowledge bases are enabled; also the Knowledge list view switch |
| Advanced Settings | 高级设置 | 詳細設定 | agent-v-2.agentDetail.configure.advancedSettings.label | Collapsible below the list in the Knowledge Retrieval dialog, holding each retrieval's name, description, and settings; also the Configure section for environment variables |
| Knowledge retrieval name | 知识检索名称 | ナレッジ検索の名前 | agent-v-2.agentDetail.configure.knowledgeRetrieval.dialog.nameLabel | Advanced Settings field for a classic knowledge base's retrieval |
| Agent-facing name | Agent 使用的名称 | Agent に表示する名前 | agent-v-2.agentDetail.configure.knowledgeFs.alias | The same field for an agent knowledge base |
| Description | 描述 | ナレッジベースの説明 | dataset-settings.form.desc | Advanced Settings field for a classic knowledge base's retrieval. The same key labels a knowledge base's own settings form, hence the ja wording. An agent knowledge base shows a question here instead (agent-v-2.agentDetail.configure.knowledgeFs.bindingDescription) |
| Query | 查询 | クエリ | agent-v-2.agentDetail.configure.knowledgeRetrieval.dialog.query.label | Advanced Settings, classic knowledge bases only |
| Agent decide | Agent 决定 | エージェントが決定 | agent-v-2.agentDetail.configure.knowledgeRetrieval.dialog.query.agent | Query option; the default |
| Custom query | 自定义查询 | カスタムクエリ | agent-v-2.agentDetail.configure.knowledgeRetrieval.dialog.query.custom | Query option |
| Custom query text | 自定义查询文本 | カスタムクエリテキスト | agent-v-2.agentDetail.configure.knowledgeRetrieval.dialog.query.customInputLabel | Field shown when Custom query is selected |
| Knowledge | 知识 | ナレッジ | agent-v-2.agentDetail.configure.knowledgeRetrieval.dialog.knowledge.label | Advanced Settings field listing a classic retrieval's knowledge bases, with **Retrieval Setting** beside it. Not the main nav Knowledge (navigation.menus.datasets) or the workflow node's Knowledge Base field |
| Agent Knowledge Base | Agent 知识库 | Agent ナレッジベース | agent-v-2.agentDetail.configure.knowledgeFs.title | No longer the Configure section name. Shown as the heading over agent knowledge bases in the Knowledge Retrieval dialog (with an n/10 count), and as the fallback name of an agent knowledge base without one. The built-in tool of the same name has no ja label, so ja shows the English |
| Access URL | 访问 URL | アクセス URL | agent-v-2.agentDetail.access.webApp.accessUrl | Access Point tab; renamed from "Web App URL" in 1.17.1. The same key labels the Workflow and Chatflow card and the Agent card |
| Set limit | 设置上限 | 上限を設定 | agent-v-2.toolCallLimit.set | Per-tool action in an Agent's tool list |
| Call limit per run | 单次运行调用上限 | 1 回の実行あたりの呼び出し上限 | agent-v-2.toolCallLimit.title | |
| Maximum calls | 最大调用次数 | 最大呼び出し回数 | agent-v-2.toolCallLimit.maximum | |
| Not executed | 未执行 | 未実行 | agent-v-2.toolCallLimit.notExecuted | Status of a tool call the limit blocked |

### External Agents

| English (UI) | Chinese (UI) | Japanese (UI) | i18n Key | Notes |
|:-------------|:-------------|:--------------|:---------|:------|
| Connect external agent | 连接外部 Agent | 外部エージェントを接続 | agent-roster.external.connect | Button under External agents |
| A2A endpoint | A2A 端点 | A2A エンドポイント | agent-roster.external.connection.endpoint | Takes the full URL of the Agent Card |
| Authentication | 身份验证 | 認証 | agent-roster.external.connection.authentication | |
| Bearer token | Bearer token | Bearer トークン | agent-roster.external.connection.bearerToken | Authentication option; zh keeps English |
| Token | Token | トークン | agent-roster.external.connection.token | |
| Verify connection | 验证连接 | 接続を検証 | agent-roster.external.connection.verify | |
| Connection verified. Authentication was not exercised. | 连接已验证。此次未检验身份认证。 | 接続を検証しました。認証の確認は行われていません。 | agent-roster.external.connection.authNotExercised | Shown when verification passes without checking the token |
| Could not verify the Agent Card. | 无法验证 Agent Card。 | Agent Card を検証できませんでした。 | agent-roster.external.connection.errors.invalidAgentCard | Shown when Verify connection fails on the Card, including a missing or invalid extended Card. A console message: zh and ja pages quote this value, while errors the API returns stay in English |
| Save | 保存 | 保存 | common.operation.save | Shared key; the last step of Connect external agent |
| Overview | 概览 | 概要 | agent-roster.external.overview.title | An external agent's main page |
| Test agent | 测试 Agent | エージェントをテスト | agent-roster.external.overview.test | Button on Overview |
| Task | 任务 | タスク | agent-roster.external.overview.testRequest | Field in the Test agent panel. The A2A Task object stays in English (General Terms) |
| Run test | 运行测试 | テストを実行 | agent-roster.external.overview.sendRequest | |
| Result | 结果 | 結果 | agent-roster.external.overview.testRun.result | Tab in the Test agent panel |
| Stop test | 停止测试 | テストを停止 | agent-roster.external.overview.testRun.stop | |
| Manage agent | 管理 Agent | エージェントを管理 | agent-roster.external.overview.manage | Menu on Overview with Disable agent and Delete agent |
| Disable agent | 停用 Agent | エージェントを無効化 | agent-roster.external.disable | |
| Delete agent | 删除 Agent | エージェントを削除 | agent-roster.external.delete | |
| Edit connection | 编辑连接 | 接続を編集 | agent-roster.external.overview.editConnection | |
| Connection verification | 连接验证 | 接続の検証 | agent-roster.external.overview.verification | Row in the Connection panel on Overview, showing when the connection was last verified |
| Check for updates | 检查更新 | 更新を確認 | agent-roster.external.cardRefresh.action | Icon button at the end of the Connection verification row; the label shows as its tooltip. Re-reads the Agent Card |
| Edit info | 编辑信息 | 情報を編集 | agent-roster.external.editInfo | Card menu in the External agents list. The Dify agent menu's `roster.editInfo` reads "Edit Info" |
| Tracing | 追踪 | トレース | agent-roster.external.overview.tracing | Switch on Overview, and the steps section in test results and run details. ja differs from Tracing (追跡) and TRACING (実行追跡) |
| The agent did not return a trace for this test. | Agent 未返回此次测试的追踪。 | このテストのトレースはエージェントから返されませんでした。 | agent-roster.external.overview.testRun.traceNotReturned | Shown under Tracing in a test result when the agent declares Traceability but sends no steps. A console message, quoted in zh and ja as here |
| Default input formats | 默认输入格式 | デフォルトの入力形式 | agent-roster.external.overview.defaultInputFormats | |
| Default output formats | 默认输出格式 | デフォルトの出力形式 | agent-roster.external.overview.defaultOutputFormats | |
| Provider documentation | 提供商文档 | プロバイダーのドキュメント | agent-roster.external.overview.providerDocs | Row under Service details; its link is View documentation |
| View documentation | 查看文档 | ドキュメントを表示 | agent-roster.external.overview.viewDocs | |
| Calls | 调用次数 | 呼び出し数 | agent-roster.external.monitoring.calls | Monitoring metric |
| Reported tokens | 已报告的 Token 数 | 報告されたトークン数 | agent-roster.external.monitoring.reportedTokens | Monitoring metric |
| Average call duration | 平均调用时长 | 平均呼び出し時間 | agent-roster.external.monitoring.averageCallDuration | Monitoring metric |
| Token reporting coverage | Token 报告覆盖率 | トークン使用量の報告率 | agent-roster.external.monitoring.tokenReportingCoverage | Monitoring metric |
| External | 外部 | 外部 | agent-roster.roster.nodeSelector.tabs.external | Tab in the Agent node's agent selector |
| Also connect {{count}} other unconnected nodes | 同时连接另外 {{count}} 个未连接的节点 | 未接続の他の {{count}} 個のノードも接続する | agent-roster.roster.nodeSelector.alsoConnectOtherNodes_other | Checkbox in the agent selector of a node whose agent was deleted. Docs drop the count: "Also connect other unconnected nodes"; zh and ja write N in its place |
| External agent wait limit | 外部 Agent 等待时限 | 外部エージェントの待機上限 | agent-roster.external.workflow.waitLimit.title | Agent node section |
| Wait limit | 等待时限 | 待機上限 | agent-roster.external.workflow.waitLimit.label | |
| End waiting | 结束等待 | 待機を終了 | agent-roster.external.workflow.waitLimit.endWaiting | On-timeout option |
| Request cancellation | 请求取消 | キャンセルを要求 | agent-roster.external.workflow.waitLimit.requestCancellation | On-timeout option |
| Cancel and retry | 取消并重试 | キャンセルして再試行 | agent-roster.external.workflow.waitLimit.cancelAndRetry | On-timeout option |
| Max retries | 最大重试次数 | 最大再試行回数 | agent-roster.external.workflow.waitLimit.maxRetries | Shown with Cancel and retry |

### Question Classifier Node Config

| English (UI) | Chinese (UI) | Japanese (UI) | i18n Key | Notes |
|:-------------|:-------------|:--------------|:---------|:------|
| Class Name | 分类名称 | クラス名 | workflow-models.nodes.questionClassifiers.outputVars.className | Output variable; classifier-facing description used in the LLM prompt |
| Class Label | 分类标签 | クラスラベル | workflow-models.nodes.questionClassifiers.outputVars.classLabel | Output variable; user-facing branch title |
| CLASS {{index}} | 分类 {{index}} | クラス {{index}} | workflow.nodes.questionClassifiers.defaultLabel | Default class title; index is 1-based |

### Knowledge Retrieval Node Config

| English (UI) | Chinese (UI) | Japanese (UI) | i18n Key | Notes |
|:-------------|:-------------|:--------------|:---------|:------|
| Query Text | 查询文本 | クエリテキスト | workflow-models.nodes.knowledgeRetrieval.queryText | Node input |
| Query Images | 查询图片 | 画像を検索 | workflow-models.nodes.knowledgeRetrieval.queryAttachment | Node input. The Knowledge Retrieval node shows it only when a selected knowledge base is multimodal; the Agent Knowledge Retrieval node always shows it |
| Query text | 查询文本 | クエリテキスト | workflow.nodes.knowledgeRetrievalV2.queryText | Agent Knowledge Retrieval node input; the classic node's label is the Query Text row |
| Metadata Filtering | 元数据过滤 | メタデータフィルタ | workflow-models.nodes.knowledgeRetrieval.metadata.title | |
| Disabled | 禁用 | 無効 | workflow-models.nodes.knowledgeRetrieval.metadata.options.disabled.title | Metadata filtering mode |
| Automatic | 自动 | 自動生成 | workflow-models.nodes.knowledgeRetrieval.metadata.options.automatic.title | Metadata filtering mode |
| Manual | 手动 | 手動設定 | workflow-models.nodes.knowledgeRetrieval.metadata.options.manual.title | Metadata filtering mode |
| Knowledge Base | 知识库 | ナレッジベース | workflow.nodes.knowledgeRetrieval.knowledge | Field that picks the knowledge bases to search; renamed from "Knowledge" in 1.18.0 (en only). Not the Knowledge Base node (workflow.blocks.knowledge-index) |
| Retrieval Setting | 召回设置 | 検索設定 | dataset.retrievalSettings | Button that opens the retrieval settings popover, and the popover's title. The same key in the Knowledge Retrieval and Agent Knowledge Retrieval nodes, an app's knowledge settings, the Agent's Knowledge Retrieval dialog, and the external knowledge base form |
| Rerank Setting | Rerank 设置 | Rerank 設定 | dataset.rerankSettings | Popover section heading, shown for multi-path retrieval. The en UI renders RERANK SETTING |
| Top K | Top K | トップ K | app-debug.datasetConfig.top_k | Retrieval setting in the retrieval settings popover, a knowledge base's retrieval settings, and the Knowledge Base node. The agent knowledge base settings label is TOP K (knowledge-space.settings.topKLabel); the general term is the Top K row |
| Score Threshold | Score 阈值 | スコア閾値 | app-debug.datasetConfig.score_threshold | The same surfaces as Top K, plus agent knowledge base settings. The general term is "score threshold" (分数阈值 / スコアしきい値); bold UI references use this row, except that existing zh/ja pages bolding 分数阈值 / スコアしきい値 stay as they are until the zh/ja UI strings settle (owner, 2026-11-06). REVIEW: zh mixes English, and the annotation setting with the same en label reads 分数阈值 (app-debug.feature.annotation.scoreThreshold.title) |

### Knowledge Retrieval Methods

| English (UI) | Chinese (UI) | Japanese (UI) | i18n Key | Notes |
|:-------------|:-------------|:--------------|:---------|:------|
| Vector Search | 向量检索 | ベクトル検索 | dataset.retrieval.semantic_search.title | |
| Full-Text Search | 全文检索 | 全文検索 | dataset.retrieval.full_text_search.title | |
| Hybrid Search | 混合检索 | ハイブリッド検索 | dataset.retrieval.hybrid_search.title | |
| Inverted Index | 倒排索引 | 逆インデックス | dataset.retrieval.keyword_search.title | Economical retrieval option in the Knowledge Base node and in the knowledge base creation and settings forms. |
| Weighted Score | 权重设置 | ウェイト設定 | dataset.weightedScore.title | Rerank strategy option |

### Knowledge Settings

| English (UI) | Chinese (UI) | Japanese (UI) | i18n Key | Notes |
|:-------------|:-------------|:--------------|:---------|:------|
| External Knowledge Base | 外部知识库 | 外部ナレッジベース | dataset.externalKnowledgeBase | |
| External Knowledge ID | 外部知识库 ID | 外部ナレッジベース ID | dataset.externalKnowledgeId | Identifier for a specific knowledge source in an external system |
| External Knowledge API | 外部知识库 API | 外部ナレッジベース連携 API | dataset.externalAPIPanelTitle | Knowledge list button and panel title. The knowledge base settings form uses dataset-settings.form.externalKnowledgeAPI (外部知识 API / 外部ナレッジベース API) |
| Service API | 服务 API | サービスAPI | dataset.serviceApi.title | |
| API Key | API 密钥 | APIキー | dataset.serviceApi.card.apiKey | Button that opens knowledge API key management, in the Knowledge list's **Service API** popover and in an agent knowledge base's **API Access** dialog. ja has no space, unlike the app key label (app-api.apiKeyModal.apiSecretKey, API キー) |
| Knowledge Base Access | 知识库访问权限 | ナレッジベースへのアクセス | app-api.apiKeyModal.knowledgeBaseAccess | Knowledge Service API key modal only: the key's scope setting |
| All Knowledge Bases | 所有知识库 | すべてのナレッジベース | app-api.apiKeyModal.scopeAllDatasets | Scope option in that modal |
| Specific Knowledge Bases | 指定知识库 | 特定のナレッジベース | app-api.apiKeyModal.scopeSpecificDatasets | Scope option in that modal |
| Creators | 创建者 | 作成者 | dataset.creatorFilter.creators | Knowledge list filter; new in 1.18.0 |
| Multimodal | 多模态 | マルチモーダル | dataset.multimodal | REVIEW: Verify this is user-facing |
| TOP K | Top K | トップ K | knowledge-space.settings.topKLabel | Agent knowledge base **Settings** > **Retrieval**; the general term is the Top K row |
| Fast | 快速 | 高速 | knowledge-space.settings.retrievalMode.fast | Agent knowledge base retrieval depth option, in **Settings** > **Retrieval**, Retrieval Test, and quality evaluations |
| Personal agents | 个人 Agent | 個人エージェント | knowledge-settings.settings.personalAgentLabel | Agent knowledge base **Settings**: the switch that lets MCP Connector connections read this knowledge base; saved with **Save changes** |
| File security scan | 文件安全扫描 | ファイルセキュリティスキャン | file-scan.policy.title | Section of a knowledge base's settings; external knowledge bases don't have it |
| Scanner | 扫描服务 | スキャナー | file-scan.policy.scanner | |
| When the scanner is unavailable | 扫描服务不可用时 | スキャナーが利用できない場合 | file-scan.policy.onUnavailable | |
| When a file cannot be scanned (encrypted or too large) | 文件无法扫描时（已加密或过大） | ファイルをスキャンできない場合（暗号化されている、またはサイズが大きすぎる） | file-scan.policy.onUnscannable | Also covers files the scanner doesn't support |
| Block files | 拦截文件 | ファイルをブロック | file-scan.policy.block | |
| Allow files | 放行文件 | ファイルを許可 | file-scan.policy.allow | |

### Tidy

| English (UI) | Chinese (UI) | Japanese (UI) | i18n Key | Notes |
|:-------------|:-------------|:--------------|:---------|:------|
| Tidy | 内容体检 | コンテンツ診断 | knowledge-space.tidy.name | Agent knowledge base only: the sidebar item and its page, which finds duplicate, overlapping, and conflicting documents. Refer to the feature by this name |
| Enable Tidy | 开启内容体检 | コンテンツ診断を有効にする | knowledge-space.tidy.enabled | Switch on the Tidy page's settings card |
| Detect factual conflicts | 检测事实冲突 | 事実の矛盾を検出 | knowledge-space.tidy.conflicts | Switch on the settings card, and the title of the dialog that turns it on |
| Copies & overlap | 重复与近似 | 重複・類似 | knowledge-space.tidy.overlapKind | Tab on the Tidy page for duplicate and overlapping documents |
| Possible conflict | 可能存在冲突 | 矛盾の可能性 | knowledge-space.tidy.conflict | Tab on the Tidy page, and the label on a conflict card |
| Use this statement | 采用这一篇的说法 | この記述を採用 | knowledge-space.tidy.adopt | Button under each side of a conflict; rewrites the other document's passage |
| Dismissed | 已忽略 | 無視済み | knowledge-space.tidy.dismissed | Status filter option on the Tidy page |
| Reviewed | 已确认 | 確認済み | knowledge-space.tidy.reviewed | Status filter option on the Tidy page |

### MCP Connector

| English (UI) | Chinese (UI) | Japanese (UI) | i18n Key | Notes |
|:-------------|:-------------|:--------------|:---------|:------|
| MCP Connector | MCP Connector | MCP Connector | knowledge-space.agents.button | Button on the agent knowledge base list and the panel it opens; untranslated in every UI language |
| My connections | 我的连接 | 自分の接続 | knowledge-space.agents.connectionsTitle | Section of the MCP Connector panel listing the member's own connections |
| Create personal token | 创建个人令牌 | 個人トークンを作成 | knowledge-space.agents.createToken | Button under **My connections**. The token works only with MCP Connector; it is not a personal access token |
| Workspace access | 工作空间访问权限 | ワークスペースのアクセス | knowledge-space.agents.workspaceTitle | Section of the MCP Connector panel that only the workspace Owner and Admins see |
| Allow members to connect personal agents | 允许成员连接个人 Agent | メンバーによる個人エージェントの接続を許可 | knowledge-space.agents.allowAgents | Switch under **Workspace access** |
| Member connections | 成员连接 | メンバーの接続 | knowledge-space.agents.membersConnections | List under **Workspace access** where the Owner and Admins can disconnect any member's connection |

### Chunking Mode Labels

| English (UI) | Chinese (UI) | Japanese (UI) | i18n Key | Notes |
|:-------------|:-------------|:--------------|:---------|:------|
| General | 通用 | 汎用 | dataset.chunkingMode.general | |
| Parent-child | 父子 | 親子 | dataset.chunkingMode.parentChild | |
| Q&A | 问答 | Q&A | dataset.chunkingMode.qa | |
| Graph | 图 | グラフ | dataset.chunkingMode.graph | |
| Full-doc | 全文 | 全体 | dataset.parentMode.fullDoc | Parent chunk mode |
| Paragraph | 段落 | 段落 | dataset.parentMode.paragraph | Parent chunk mode |

### Document Processing

| English (UI) | Chinese (UI) | Japanese (UI) | i18n Key | Notes |
|:-------------|:-------------|:--------------|:---------|:------|
| Index Method | 索引方式 | インデックス方法 | dataset-creation.stepTwo.indexMode | |
| High Quality | 高质量 | 高品質 | dataset-creation.stepTwo.qualified | Index quality level |
| Economical | 经济 | 経済的 | dataset-creation.stepTwo.economical | Index quality level |
| Chunk Settings | 分段设置 | チャンク設定 | dataset-creation.stepTwo.segmentation | |
| Text Pre-processing Rules | 文本预处理规则 | テキストの前処理ルール | dataset-creation.stepTwo.rules | |
| Preview Chunk | 预览块 | チャンクをプレビュー | dataset-creation.stepTwo.previewChunk | |
| Data Source | 选择数据源 | データソース | dataset-creation.steps.one | Wizard step 1 label |
| Document Processing | 文本分段与清洗 | テキスト進行中 | dataset-creation.steps.two | Wizard step 2 label |
| Execute & Finish | 处理并完成 | 実行と完成 | dataset-creation.steps.three | Wizard step 3 label |
| Import from file | 导入已有文本 | テキストファイルからインポート | dataset-creation.stepOne.dataSourceType.file | |
| Sync from Notion | 同步自 Notion 内容 | Notion から同期 | dataset-creation.stepOne.dataSourceType.notion | |
| Sync from website | 同步自 Web 站点 | ウェブサイトから同期 | dataset-creation.stepOne.dataSourceType.web | |

### Document Status Labels

| English (UI) | Chinese (UI) | Japanese (UI) | i18n Key | Notes |
|:-------------|:-------------|:--------------|:---------|:------|
| Enabled | 已启用 | 有効 | dataset-documents.list.status.enabled | |
| Disabled | 已禁用 | 無効 | dataset-documents.list.status.disabled | |
| Archived | 已归档 | アーカイブ済み | dataset-documents.list.status.archived | |
| Available | 可用 | 利用可能 | dataset-documents.list.status.available | |
| Indexing | 索引中 | インデックス化中 | dataset-documents.list.status.indexing | |
| Queuing | 排队中 | キューイング中 | dataset-documents.list.status.queuing | |
| Paused | 已暂停 | 一時停止中 | dataset-documents.list.status.paused | |
| Error | 错误 | エラー | dataset-documents.list.status.error | |
| Ready | 就绪 | 準備完了 | knowledge-space.documentStatus.ready | Agent knowledge base document status and list filter. Not the Workflow as Tool status Ready (已就绪) |

### Golden Question Status Labels

| English (UI) | Chinese (UI) | Japanese (UI) | i18n Key | Notes |
|:-------------|:-------------|:--------------|:---------|:------|
| Active | 有效 | 有効 | knowledge-quality.qualityPage.goldenStatus.active | Agent knowledge base, **Quality** page; evaluations run only these |
| Draft | 草稿 | 下書き | knowledge-quality.qualityPage.goldenStatus.draft | |
| Paused | 已暂停 | 一時停止 | knowledge-quality.qualityPage.goldenStatus.paused | Not the document status Paused (一時停止中) |
| Stale | 已过时 | 要更新 | knowledge-quality.qualityPage.goldenStatus.stale | |

### Document Embedding Modes

| English (UI) | Chinese (UI) | Japanese (UI) | i18n Key | Notes |
|:-------------|:-------------|:--------------|:---------|:------|
| Chunking Setting | 分段模式 | チャンキングモード | dataset-documents.embedding.mode | Section heading |
| Custom | 自定义 | カスタム | dataset-documents.embedding.custom | Chunking Setting value for General-mode documents during processing |

### Evaluation

| English (UI) | Chinese (UI) | Japanese (UI) | i18n Key | Notes |
|:-------------|:-------------|:--------------|:---------|:------|
| Evaluation | 评测 | Evaluation | evaluation.title | Sidebar entry and page title for Workflow apps, snippets, and classic knowledge bases |
| Evaluation | 评估 | 評価 | agent-v-2.agentDetail.sections.evaluation | An Agent's sidebar entry; zh differs from the other targets' 评测 |
| Evaluation Framework | 判定框架 | 評価フレームワーク | evaluation.judgeFramework.title | |
| Judge Model | 判定模型 | Judge Model | evaluation.judgeModel.title | |
| Add Metric | 添加指标 | Add Metric | evaluation.metrics.add | |
| Custom metrics | 自定义指标 | Custom metrics | evaluation.metrics.custom.footerTitle | Entry in the **Add Metric** menu |
| Variable Mapping | 变量映射 | Variable Mapping | evaluation.metrics.custom.mappingTitle | Custom evaluator card |
| Judgment Conditions | 判定条件 | Judgment Conditions | evaluation.conditions.title | |
| Add Condition | 添加条件 | Add Condition | evaluation.conditions.addCondition | Not the Knowledge Retrieval metadata filter's 条件追加 (ja) |
| Input Fields | 输入字段 | Input Fields | evaluation.batch.tabs.input-fields | Batch test panel tab |
| Download XLSX Template | 下载测试集模版 | Download XLSX Template | evaluation.batch.downloadTemplate | zh 模版 as stored |
| Upload & Run Test | 上传并运行测试 | Upload & Run Test | evaluation.batch.uploadAndRun | evaluation.pipeline.uploadAndRun has the same strings and no render site |
| Run Test | 运行测试 | Run Test | evaluation.batch.run | |
| Test History | 测试历史 | Test History | evaluation.batch.tabs.history | Batch test panel tab; evaluation.history.title has the same strings |
| Test Details | 测试详情 | Test Details | evaluation.results.title | |
| Export | 导出 | Export | evaluation.results.export | In **Test Details**; not common.operation.export (ja エクスポート) |
| Cancel run | 取消任务 | Cancel run | evaluation.history.actions.cancel | A run's menu in **Test History** |
| Retry run | 重试任务 | Retry run | evaluation.history.actions.retry | |
| Download result | 下载结果文件 | Download result | evaluation.history.actions.downloadResultFile | |
| Download test file | 下载测试文件 | Download test file | evaluation.history.actions.downloadTestFile | |
| Publish as Evaluation Workflow | 发布为评测工作流 | 評価ワークフローとして公開 | workflow.common.publishAsEvaluationWorkflow | **Publish** menu, before the first publish |
| Switch to Evaluation Workflow | 切换为评测工作流 | 評価ワークフローに切り替える | workflow.common.switchToEvaluationWorkflow | **Publish** menu of a published standard workflow |
| Switch to Standard Workflow | 切换为标准工作流 | 標準ワークフローに切り替える | workflow.common.switchToStandardWorkflow | **Publish** menu of an evaluation workflow |
| Records | 记录 | 記録 | dataset-hit-testing.records | Classic knowledge base, **Retrieval Testing** page |
| AND | 且 | AND | evaluation.conditions.logical.and | Joins judgment conditions; not the If/Else node's and (ja かつ) |
| OR | 或 | OR | evaluation.conditions.logical.or | |
| Number | 数值 | Number | evaluation.conditions.valueTypes.number | Output type in the judgment condition picker |
| Boolean | 布尔 | Boolean | evaluation.conditions.valueTypes.boolean | |
| String | 文本 | String | evaluation.conditions.valueTypes.string | Shown for every output type other than Number and Boolean |

### Evaluation Run Status Labels

| English (UI) | Chinese (UI) | Japanese (UI) | i18n Key | Notes |
|:-------------|:-------------|:--------------|:---------|:------|
| Pending | 等待中 | Pending | evaluation.history.status.pending | **Test History**; docs show statuses in inline code, not bold |
| Running | 运行中 | Running | evaluation.history.status.running | |
| Completed | 已完成 | Completed | evaluation.history.status.completed | |
| Failed | 失败 | Failed | evaluation.history.status.failed | |
| Cancelled | 已取消 | Cancelled | evaluation.history.status.cancelled | |

### LLM Node Config

| English (UI) | Chinese (UI) | Japanese (UI) | i18n Key | Notes |
|:-------------|:-------------|:--------------|:---------|:------|
| context | 上下文 | コンテキスト | workflow-models.nodes.llm.context | LLM node field; stored lowercase and shown as CONTEXT. Docs write **Context**, as the Knowledge Retrieval and Agent Knowledge Retrieval node pages already do (an exception to recording the stored case). The variable inserted into the prompt is "Context" (common.promptEditor.context.item.title). |
