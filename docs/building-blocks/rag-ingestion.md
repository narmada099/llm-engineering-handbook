# What should a searchable passage contain?

A compatibility table lists several doorbells. Its columns are *Device*, *Power type*, and *Package detection*. The search system returns just this line.

> D2 | wired | yes

A person who can see the table knows what *yes* refers to. A model that receives only the row has to guess. Fixing this starts before the first search.

## Beginner · Keep the words that make a passage intelligible

A **chunk** is a piece of source material you make searchable. Keep a heading with the paragraph it describes. When indexing table rows, retain headers and units. Save the source ID and revision so the app can show where the result came from.

Take any indexed passage out of its document and read it in isolation. Can you tell which product it describes, what the value means, and when it applies? Try that before picking a chunk length.

## Senior · Build the update path

```mermaid
flowchart LR
    D["Source publishes a revision"] --> P["Parse headings and tables"]
    P --> C["Create passages with context"]
    C --> M["Attach source ID, revision, and scope"]
    M --> I["Validate the indexed revision"]
    I --> A["Make the revision searchable"]
```

For Markdown, splitting at headings is a straightforward baseline. For PDFs, inspect whether the parser kept rows intact and avoided stitching together unrelated columns. The embedding cannot recover relationships the parser lost.

Keep a record of which revision is active. If ingesting an update fails partway through, you can keep serving the last eligible revision while you retry. For a deletion or access revocation, enforce the new restriction before serving a stale copy. Check whether snippets, caches, and source links also reflect the change.

## Staff · Choose an ingestion policy by source type

A table-aware splitter may fix compatibility questions and make short FAQs harder to rank. Compare results by document type and query before applying it everywhere. A mixed policy can be worth operating if the improvement is concentrated in one source type. Put source, index, and parser versions in the trace so you can tell which change caused a regression.

**Interview follow-up · Why did increasing chunk size help one case and hurt another?**

<details>
<summary>Compare your reasoning</summary>

It may have restored a heading or units in one case. It can also combine several products or conflicting rules in the other. I’d inspect the evidence for both examples and compare policies on a set grouped by content type.

</details>

**Further reading.** This experiment shows what happens when each chunk carries information about where it came from. [Anthropic’s contextual retrieval article](https://www.anthropic.com/research/contextual-retrieval)

[Next · How do you evaluate an LLM application?](evaluation.md)
