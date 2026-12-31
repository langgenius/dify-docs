# The Research Summary (S5)

The summary is what the drafter writes from, so its shape becomes the page's shape and its frame decides what the drafter does with a fact. It opens with its contract and mental model, groups facts under the question each section answers, and closes with what the page does not carry.

So the summary already has the structure the style guide asks of the page. Its sections follow the reader's order and cover the task the page's readers share, at the depth the page's genre allows. Each section also says where its question comes from (a user report, a product change, or a prediction), because a section built only on a prediction is the first to challenge when building the summary from the approved S4 brief.

## The shape

```md
# Facts: [the page], verified at [repo, ref]

Every fact in a question-headed section is verified. Add no product fact
that is not on this sheet, and do not state every fact that is: a fact
goes on the page because it supports the mental model or changes what the
reader does or decides. The closing lists hold what stays off the page,
unverified claims included. Facts marked "background" are here so you
understand the product; the reader would not ask for them, so they stay
off the page too, marked in place rather than repeated in the lists.

## The writing task
[The page, its place in the nav, what it links to, and which sections are
being written.]

## Reader
[The persona, what they were just doing, and what they need next. The
reader block at the top of the drafting turn is filled from this.]

## Mental model
[1–2 plain sentences agreed at S4: how the reader should picture this
feature and how it differs from adjacent features. Weave this model
through the whole page, not only the opening.]

## [Section]: [the question the reader brings to it, in their words] ([where it comes from])
- [A fact that answers it, in product vocabulary, with the actor named and no claim about how long anything takes.]
- background: [a fact the drafter needs to understand the product.]

## Vocabulary
[The product's words, and the UI labels, bold when named as controls.]

## Visible in the UI at the moment of use: do not describe
- [What the screen shows when the reader is there, minus what is consequential enough to repeat: data loss, permissions, cost.]

## Not on this page
- [Owned by another page under the style guide's one-home rule, with the link. Not true. Internal. Unverified, recorded here so it is reported and never stated.]
```

The session that did the research owns the two closing lists: what another page carries and what the screen shows are decisions about the doc set and the product, made with both in view. The drafter owns the rest, sentence by sentence: whether this reader, at this section, would ask for this fact. That judgment needs room, so the summary reaches the drafter slightly fuller than the page will be. A summary trimmed to exactly the page is an outline with facts, and it gets transcribed.

A trap or exception enters a question-headed section only when you can say, in the reader's terms, when they will run into it, as in "a conversation that started in your range but continued past its end". One you can only state from the code, such as a run kept because another log still refers to it, goes in as background: a reader who cannot recognize their own case cannot act on the warning, and a drafter handed it as a reader fact will write it up as one. Defensive safeguards and fallback behaviors the system handles on its own (where knowing them changes nothing the reader configures, does, or decides) belong in background for the same reason.

## One section, and the prose it became

A section of the summary for a page about testing a knowledge base:

```md
## Bad cases: the right chunk didn't come back, or came back too low. What do I do? (product change)
- From a run in Retrieval Test, click **Make bad case** and pick the reason: **Retrieval miss** (the chunk did not come back at all) or **Low score** (it came back ranked too low).
- A retrieval miss: first check how the document was processed (Review Processed Documents page); if it looks fine, widen the search with a deeper retrieval depth, a higher Top K, or a lower score threshold.
- A low score: a different rerank model, since the rerank model assigns the scores.
- Cases wait in **Quality** > **Bad cases**. **Replay** reruns the question with the current settings; **Promote** turns a case that now passes into a golden question and closes it; **Ignore** closes a case you will not fix.
- Bad cases also open on their own when a query from an app returns nothing.
- background: the knowledge base's reasoning model judges whether an app's empty result was a genuine miss before opening the case, and tags the case as coming from a workflow.
- background: one open bad case per query; a second for the same query is refused.
```

What the drafter wrote from it:

> When the right chunk is missing or ranked too low, under the run's results, click **Make bad case** and select the reason. Each points to a different fix:
>
> - **Retrieval miss**: the chunk didn't come back at all. First check how the document was processed in [Review Processed Documents](...). If it looks fine, widen the search with a deeper [retrieval depth](#retrieval-depth), a higher **Top K**, or a lower **Score Threshold** under [Retrieval Settings](#retrieval-settings).
> - **Low score**: the chunk came back but ranked too low. The rerank model assigns the scores, so try a different rerank model.
>
> Cases wait in **Quality** > **Bad cases**. After a fix, click **Replay** to rerun the question with the current settings. If the result is now right, click **Promote** to turn the case into a golden question and close it. **Ignore** closes a case you won't fix.
>
> Bad cases also open on their own when a question from one of your apps comes back with nothing, so check the list once your apps are live, not only while you're testing.

The two background facts stayed off the page. The fix for each reason went in whole, because that is the judgment the reader came for. The last bullet became a sentence with the reader's next move, which the summary did not state and did not need to: the product fact is the sheet's to verify, and what the reader does with it is the drafter's to say.
