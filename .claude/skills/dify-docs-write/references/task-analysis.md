# Pre-Write Alignment: Mental Model, Tasks & Friction Points (S3)

The pre-draft half of reader empathy: align on how readers should understand the feature, what they are trying to do, and where they would actually get stuck before any prose exists. (`dify-docs-reader-test` is the post-draft blind-spot check.)

Use this same lightweight shape whether the work is one short page or a multi-page feature. Let the feature's real scope set the length rather than forcing empty slots.

## Output schema

```markdown
## Mental Model
[1–2 plain sentences: what this is, what it lets the user do, and how it differs from adjacent features. This anchors the opening and runs through every section.]

## Tasks & IA
- [Real user goals. List only what readers actually arrive to do; never invent artificial setup/build/maintain splits for a single-task feature.]
- **Placement & changes**: [page count, nav home, genre and depth, sibling entry points to update]

## Must-Cover Friction Points (typically 3–5)
- [Question or trap that passes the filter below] (answer: [one sentence + verified evidence, or OPEN])

## Borderline Candidates (at most 2–3, one line each)
- [Blind-spot question a new reader might ask that isn't an obvious blocker; owner picks keep or cut]

## Out of Scope / Routed Elsewhere
- **Leave off the page**: [obvious UI mechanics, internal limits, or content owned by another page]
- **UI findings / product gaps**: [answers that belong in the product UI or have no good answer yet; report, never paper over in prose]
```

## Friction Filter (how to avoid filler questions)

Before putting a question under **Must-Cover Friction Points**, run a quick "use it without reading docs" check (preferring a live test on new UI when available). Keep a question only if it fits one of four categories:

1. **Invisible prerequisite**: without it, the feature fails or silently disappears (for example, voice controls staying hidden when no default Speech-to-Text model is set).
2. **Unexplained choice**: the UI shows an option or setting without explaining what changes when the user picks each value (for example, an unlabeled reasoning-effort dropdown).
3. **Counter-intuitive consequence or boundary**: an action behaves differently from what a user assumes, especially around data loss, billing, or undo (for example, **Undo** not reverting created variables).
4. **Adjacent-feature split**: readers can easily confuse this with a nearby surface (for example, Point and Talk vs. App Builder, or single-app MCP vs. workspace MCP).

Self-evident buttons, confirmation dialogs, and routine canvas flows stay off the list. If a question might still trip up a newcomer without fitting cleanly above, put at most 2–3 one-liners under **Borderline Candidates** for a quick keep or cut call, and rely on `dify-docs-reader-test` after drafting to catch any remaining blind spots.

## Routing rules

- **docs**: changes what the reader does or decides and is not visible in the UI at the moment of need.
- **ui-finding**: belongs in the interface at the moment of need (label, tooltip, empty state, default). Surface to the owner; do not pad docs to compensate silently.
- **product-gap**: no good answer exists in product or docs. Report plainly.
