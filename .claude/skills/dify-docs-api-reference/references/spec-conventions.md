# Spec Conventions

The single source of truth for how every element of a Dify OpenAPI spec must be written. Load this when writing, editing, or auditing a spec. SKILL.md owns the workflow and code-verification method; this file owns the formatting, structural, and readability rules.

Every schema constraint, status code, error code, and example value here is subordinate to the code: transcribe `Field()` arguments verbatim and verify against the controller (see SKILL.md). These conventions govern *how to express* what the code dictates, never *what* it dictates.

## Contents

- Endpoint Summaries
- operationId
- Descriptions
- Parameters
- Success Responses
- Error Responses
- Schemas
- Examples
- Standard Texts
- x-codeSamples
- Tag Naming
- Endpoint Ordering

## Endpoint Summaries

Imperative verb, Title Case, verb-object order (`Upload File`, not `File Upload`). Standard vocabulary:

| Verb | Method | When to use |
|------|--------|-------------|
| `Get` | GET | Single JSON resource by ID or fixed path |
| `List` | GET | Collection (paginated array) |
| `Download` | GET | Binary file content |
| `Create` | POST | New persistent resource |
| `Preview` | POST | Show what an operation would do, changing nothing |
| `Send` | POST | Message or request dispatch |
| `Submit` | POST | Feedback or input on existing resource |
| `Upload` | POST | File upload |
| `Convert` | POST | Format transformation |
| `Run` | POST | Execute workflow or process |
| `Stop` | POST | Halt running task |
| `Cancel` | POST/DELETE | Withdraw a background task or job, pending or running |
| `Configure` | POST | Enable/disable setting |
| `Rename` | POST | Rename existing resource |
| `Update` | PUT/PATCH | Modify fields on existing resource |
| `Delete` | DELETE | Remove resource |

`Retrieve` is not used; `Get` or `List` covers it.

## operationId

Pattern: `{verb}{AppType}{Resource}`.

| App Type | Prefix | Examples |
|----------|--------|---------|
| Chat | `Chat` | `createChatMessage`, `listChatConversations` |
| Chatflow | `Chatflow` | `createChatflowMessage` |
| Workflow | `Workflow` | `runWorkflow`, `getWorkflowLogs` |
| Completion | `Completion` | `createCompletionMessage` |
| Knowledge | *(none)* | `createDataset`, `listDocuments` |

Legacy operationIds keep their names, because a changed operationId breaks SDK users. The convention applies to new endpoints only.

## Descriptions

A developer arrives with a task; each operation answers, in order: what does this do → what must I send → what comes back → what can go wrong.

- **First sentence = contract.** A third-person verb stating the call's effect ("Uploads a file and returns its `id` for later requests to reference."). No feature-speak ("enabling multimodal understanding…") and no doc-narration ("This endpoint allows…").
- **User-centric.** Name by what a developer wants to accomplish, not by what the code does (e.g., `Download`, not `Preview`, for an endpoint that serves raw file bytes).
- **Must add value.** `"Session identifier."` is a label, not a description. Write `"The \`user\` identifier provided in API requests."`
- **Concepts live in guides; operations link.** Never re-explain auth, SSE parsing, or end-user identity inline — one clause plus the guide link: [Get Started](/en/api-reference/guides/get-started), [SSE Streaming](/en/api-reference/guides/streaming), [End User Identity](/en/api-reference/guides/end-user-identity), [Human Input Flow](/en/api-reference/guides/human-input-flow), [Errors](/en/api-reference/guides/errors).
- **Terminology consistency.** All user-facing text within a spec uses one term per concept: "chunk" not "segment", "knowledge base" not "dataset". Code-derived names (paths, field names, schema names) stay as-is.
- **No release numbers.** The spec describes the current release for Community Edition and Dify Cloud readers alike. Where the two behave differently, name the product (Dify Cloud, self-hosted Dify), never a version, and remove the difference once the next Community Edition release closes it.
- **Nullable/conditional fields.** Explain when the field is present or `null`.
- **Backtick all values**: literal values, field names, code references.
- **Space between numbers and units**: `100 s`, `15 MB`, not `100s`, `15MB`.
- **One concern per paragraph.** Split multi-concern text with `\n\n`, and turn enumerations (operator sets, event lists, mode choices) into bullets. A paragraph or list item keeps to the style guide's limit of about three rendered lines, four at most. Inline code renders as chips wider than its character count, so count a code span at about one and a half times its length; code-dense text reaches the limit sooner than prose does. This holds for every `description`: endpoint, parameter, response, schema field, and shared components (`securitySchemes` renders on every page).
- **No spaces around em dashes** (`early—HTTP`, never `early — HTTP`); choose other marks as formatting guide § Punctuation says.

### Endpoint vs parameter descriptions

| Field | Scope |
|---|---|
| Endpoint `description` | What the endpoint does, plus any whole-API surprise (cascading delete, long-poll duration). As short as the contract allows; parameter-scoped facts move into parameter descriptions. |
| Parameter `description` | Field meaning, valid values, deprecation, normalization, and when to use it vs an alternative. |

If the endpoint description explains a parameter, move it down.

❌ "Remove one or more tag bindings from a knowledge base. Provide tag IDs in `tag_ids`. The legacy `tag_id` field is still accepted for single-tag requests and is normalized into `tag_ids` server-side; supply at least one of the two."

✅ Endpoint: "Remove one or more tags from a knowledge base."
   `tag_ids`: "Tag IDs to unbind. Required unless the legacy `tag_id` is provided."
   `tag_id`: "Legacy single-tag form. Normalized into `tag_ids` server-side. Use `tag_ids` for new integrations."

### Cross-API links

When a description mentions another endpoint, link it with the language prefix and English slugs: `/{lang}/api-reference/{en-tag-kebab}/{en-summary-kebab}` (identical across languages except the prefix; translate only the link text). For parameters whose valid values come from another endpoint, use the source-link table in [Standard Texts](#standard-texts).

## Parameters

- Every parameter has a `description`, and a specific one: `"Available options."` tells the developer nothing.
- **Schema constraints match code exactly.** Transcribe `Field()` arguments verbatim; never round or "correct" (`Field(le=101)` → `"maximum": 101`, not 100).
- Mark `required` accurately from the code.
- **No `example` field on parameters**; use the request body `examples` instead.
- **Schema metadata is not repeated in descriptions.** If `default: 20` is in the schema, the description leaves it out; Mintlify renders both.
- **Enum values are not repeated in descriptions**, except to say when to choose each one.
- **Request string fields**: use `enum` for known value sets. Trace string fields through the service layer for hidden enums (`StrEnum` cast, `Literal`, validation against a fixed list); if any exist, the spec carries `enum`. Exception: leave genuinely dynamic/provider-specific fields (e.g., `voice`, `embedding_model_name`) without `enum`.
- **Response fields** carry no `enum`, because Mintlify renders a duplicate "Available options" list. The values are explained in the `description` instead.

## Success Responses

- Only 200/201 as the primary response. For multiple modes (blocking/streaming), use markdown bullets in the 200 `description`.
- **Every 200/201 JSON response carries at least one `examples` entry** with realistic values.
- **Response body matches actual API output, not the Pydantic entity.** Response converters (e.g., `convert_blocking_full_response`) may flatten, restructure, or inject fields; read the converter.
- **Streaming endpoints**: verify the event-type `enum` against the events the task pipeline actually yields; every event type needs a corresponding discriminator mapping entry.
- **Streaming schema descriptions** follow one template: a one-line parse pointer to the [SSE Streaming guide](/en/api-reference/guides/streaming) (never re-explain `data:` parsing inline), an **Events by app type** map (reply events, then the closing sequence per outcome), add-ons (TTS, reasoning), common payload fields. Field-level detail lives in the event tables; the narrative never re-tells them.
- **Binary/file responses**: use `content` with the right media type and `{ "type": "string", "format": "binary" }` (`audio/mpeg` for fixed-format audio, `application/octet-stream` for generic files; when the code selects the media type at runtime from a known set, enumerate those types under `content` — the controller annotation may say octet-stream only because Swagger 2 cannot express the selection, and this spec is OpenAPI 3). Put details in the response `description`, not the endpoint description.
- **Schema description duplication**: when a response uses `$ref`, the referenced schema has no top-level `description`, because Mintlify renders both.

## Error Responses

Each endpoint lists its specific error codes, grouped by HTTP status. Document only errors the endpoint actually raises (trace `except` → `raise` → exception class); a code carried over from a sibling endpoint without that trace is a phantom.

### Deriving the error code and message

The wire `code` and `message` per exception kind are defined once, in `codebase-paths.md` § "How error responses actually render" — use that table. The two writing rules:

- Never use the Python class name as the code when an `error_code` attribute exists.
- The example `message` is the exact string constructed at the raise site (constructor argument, or the class-default `description` only when no argument is passed) — never a log line, never an invented phrase.

### When NOT to add an error

- **Fire-and-forget methods**: if the service method returns `None` and never raises, document no error for it.
- **Unreachable `except`**: confirm the service method actually raises the caught exception for this endpoint before documenting it.
- **No custom handling**: if the controller only uses `@validate_app_token` with no `try/except`, the only error is 401 (global auth), and there is no error section to add.

**Cloud-only errors still count.** The billing decorators in `wraps.py` raise `Forbidden` (403) and quota/rate-limit errors only on Dify Cloud (`BILLING_ENABLED`), but the specs document them anyway (as `forbidden`, `provider_quota_exceeded`, `rate_limit_error`). Keep them on the write endpoints they guard; do not drop them as self-host-irrelevant.

### Error format

- **No `$ref` schema** in error responses; omit `"schema"` entirely.
- `description` lists the error codes as markdown bullets with backticked names. **Each bullet names the trigger condition** ("the file's extension is on the deployment's blacklist"), never a restatement of the code name ("File type not allowed.").
- **Examples required** for every error response (provides the Mintlify dropdown selector). No unresolved format placeholders like `{message}`; use realistic static text.

## Schemas

- **Prefer inline** over `$ref` for simple objects; use `$ref` only for genuinely reused or complex schemas.
- **Array items must define `properties`**; no bare `"type": "object"`, which Mintlify renders as `object[]` with no expandable fields.
- **`required` arrays on request schemas only.** A response schema carries none.
- **`oneOf` options**: each option object needs a descriptive `title`, and the parent schema (the `oneOf` wrapper) has no `description`.

## Examples

- **Realistic values only**: real-looking UUIDs, timestamps, text, metadata.
- **Verify values against code.** Enum-like fields must use values the code actually returns or accepts.
- Request and response examples must correspond.
- **Titles**: `"summary": "Request Example"` (single) or `"summary": "Request Example - Streaming mode"` (multiple; spaced hyphen, matching the existing specs). For error examples, use the error code as the summary; when several examples on one response share a code, add a short parenthetical that tells them apart: `invalid_param (filename)`. The parenthetical is what tells the reader which case the example shows, so zh and ja translate it like any label: the code stays as written and the parenthetical goes in full-width brackets with no space before them, `invalid_param（文件名）`, `invalid_param（ファイル名）`. An identifier inside the parenthetical stays verbatim: `invalid_param（indexing_technique）`.

## Standard Texts

Same concept, same words, across all operations.

- **`user` field**: "End-user identifier, defined by your app and unique within it." + the operation's ownership/scoping rule if one exists + "See [End User Identity](/en/api-reference/guides/end-user-identity)." (Adapt the middle, keep the frame.)
- **Provider identifiers**: format `organization/plugin_name/provider_name` (e.g. `langgenius/openai/openai`); a bare name expands to `langgenius/<name>/<name>` and works only for langgenius-published plugins; response fields may return the legacy bare form.
- **Pagination**: `page` is "Page number." — constraints live in the schema; add prose only for real semantics (e.g. a server-side cap).
- **Sourceable values name their source** (once per operation, at the first relevant parameter):

| Parameter | Source link |
|---|---|
| `conversation_id` | [List Conversations](/en/api-reference/conversations/list-conversations) |
| `message_id` | [List Conversation Messages](/en/api-reference/conversations/list-conversation-messages) |
| `dataset_id` | [List Knowledge Bases](/en/api-reference/knowledge-bases/list-knowledge-bases) |
| `document_id` | [List Documents](/en/api-reference/documents/list-documents) |
| `segment_id` | [List Chunks](/en/api-reference/chunks/list-chunks) |
| `upload_file_id`, file references | [Upload File](/en/api-reference/files/upload-file) |
| `tag_id` | [List Knowledge Type Tags](/en/api-reference/tags/list-knowledge-tags) |
| `metadata_id` | [List Metadata Fields](/en/api-reference/metadata/list-metadata-fields) |
| `annotation_id` | [List Annotations](/en/api-reference/annotations/list-annotations) |
| `task_id` | the streaming events of [Send Chat Message](/en/api-reference/chat-messages/send-chat-message) / [Run Workflow](/en/api-reference/workflow-runs/run-workflow) |
| `workflow_run_id` | the run response / stream of [Run Workflow](/en/api-reference/workflow-runs/run-workflow) |
| `form_token` | the `human_input_required` event; see [Human Input Flow](/en/api-reference/guides/human-input-flow) |
| `inputs` field names | [Get App Parameters](/en/api-reference/applications/get-app-parameters) |
| embedding/rerank model + provider | [Get Available Models](/en/api-reference/models/get-available-models) |

## x-codeSamples

Do not add `x-codeSamples`; `lint_specs` flags any occurrence. A hand-written sample replaces Mintlify's generated snippets for the whole operation: the playground stops reflecting typed values, and readers lose every language tab but the one provided. Autogen handles all body types — `multipart/form-data` renders as `--form`, typed values appear live, and the pristine snippet draws from schema `default`s and the request-body example. A query parameter without a `default` is absent until typed; accept that gap rather than invent a `default` the API does not have. SSE consumption mechanics (curl's `--no-buffer`) live in the [SSE Streaming guide](/en/api-reference/guides/streaming).

## Tag Naming

Plural for countable resources (`Chats`, `Files`, `Conversations`); singular for uncountable nouns or abbreviations (`Feedback`, `TTS`); Title Case.

## Endpoint Ordering

CRUD lifecycle: POST create → GET list/detail → PUT/PATCH update → DELETE.

Exception: tags without a create operation (e.g., Conversations): GET list first; a non-create POST goes after the GETs but before PUT/DELETE.
