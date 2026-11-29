# Does Removing a Transcript Passage Update Copied Research Notes?

Canonical: <https://instascript.app/qualitative-transcript-derived-copies>

No. Editing one transcript does not by itself update a separately saved quotation, summary, slide or export. Identify the affected source passage and version, trace the copies you know about, and record which copies were inspected. Leave unknown destinations unresolved. A clean current transcript cannot certify that every earlier derivative was updated.

[Download the derived-copy review worksheet (CSV)](/data/qualitative-transcript-derived-copies-worksheet.csv)

## What exactly changed?

For qualitative research transcription, distinguish a change to a source document from the state of material derived from it. A revised transcript might omit a passage while an earlier excerpt remains in a coding memo. A summary can preserve information without preserving the original wording. An export can remain unchanged after its source tab is edited.

The [ATLAS.ti documentation guide](https://atlasti.com/research-hub/data-documentation-qualitative-research) already discusses recording transformations, secondary datasets and version locations. The [Harvard recording guide](https://guides.library.harvard.edu/c.php?g=796889&p=10476360) connects transcription choices to a study's method and discusses revision of automatic output. Our contribution is the particular fictional dependency inventory below. It makes no claim that documenting research transformations is a new idea.

Decisions about retaining, restricting, revising or removing real research material belong to the project's approved processes. This exercise inventories supplied relationships; it does not decide what a project is permitted or required to do. Keep any real inventory and content in the project's approved environment.

## Our fictional exercise: one edit, several independent copies

Everything in COPY-R29 is authored fictional training material. There is no participant, recording, recognition run, listening check or real removal request. On November 29, 2026, we ran a standalone Node exercise over embedded text objects. It reads no research files, sends no network requests and deletes nothing. Its output describes only the objects and relationships explicitly supplied to it.

In invented transcript T1 version V1, passage P2 reads **The evening desk opens on Fridays.** A later supplied version, T1 V2, replaces that passage with **[passage omitted in this practice version]**. We do not invent a reason for the edit. Neither version is certified against audio. The phrase is simply a marker for demonstrating independent stored copies.

![An edit changes one version, while independently saved copies retain their own text](/assets/research-derived-copies/01-wide-v2.svg)

Original fictional COPY-R29. Copy relationships are supplied provenance, not automatically discovered links.

The fixture contains Q1, a saved quotation copied from T1 V1 P2; S1, an authored summary derived from Q1; and D1, a slide note derived from S1. Q1 retains the exact sentence. S1 says **Friday evening access is available.** D1 says **Weekly evening availability**. The latter two strings contain none of the full marker sentence. Their supplied links still connect them to the changed passage through the earlier copies.

The exercise also contains Q2, a quotation from a different passage, T1 V1 P3. It is not marked affected by this particular P2 edit. U1 is a note with unknown provenance and the text **Friday opening**. Its relevance remains unresolved. Finally, X1 is an independently authored control with exactly the marker sentence and a supplied unrelated source. Matching wording alone must not turn X1 into a descendant of T1 P2.

### Observation one: a clean current version leaves old objects unchanged

The current transcript object T1 V2 contains no exact marker sentence. Q1 still contains it. This is expected because the fixture supplies two independent strings; changing one does not mutate another. A check confined to V2 therefore misses the saved quotation. A changed file hash could identify different bytes, but would not establish that every destination received the new version.

In a real review, record the particular artifact and version inspected. A statement such as “current transcript checked” describes a smaller scope than “all known derived copies checked.” Downloading a fresh file also does not demonstrate what happened to an earlier saved download. Keep the observation tied to the actual object rather than extending it to an entire project.

### Observation two: exact text and supplied lineage answer different questions

Exact sentence search finds Q1 and X1 in the six supplied copy objects. Following the declared passage-level provenance identifies Q1, S1 and D1 as descendants of T1 V1 P2. The two methods therefore produce different sets. Search catches the unchanged quotation and the unrelated wording control; the relationship inventory also reaches the transformed summary and slide note.

The script is not a semantic detector. It does not infer that **Weekly evening availability** means the same thing as the marker sentence. D1 is included because we explicitly supplied its parent S1. If that link were missing, the script would have no basis for reconstructing it. This is why an inventory can guide inspection while still depending on incomplete records.

### Observation three: missing provenance remains unknown

U1 has no declared parent and is labelled unknown. It appears in a separate unresolved list rather than being approved as unaffected. Q2 and X1 have supplied unrelated provenance and are not descendants of the target passage within this fixture. That result is a scoped graph observation, not a certification of their meaning, permissions or safety.

Suppose another note has been copied to a destination that the fixture does not list. The exercise cannot discover it. A report containing three descendants does not imply that only three exist in a real project. Likewise, a reviewer cannot convert “no link recorded” into “no relationship exists.” Record the coverage boundary and the next person or process able to investigate it.

### Observation four: enumeration does not complete a review

All three descendants begin with an inspection status of pending. Finding D1 does not revise its wording, remove its contribution from an interpretation or update a distributed presentation. Those are separate project actions. If a permitted reviewer changes one artifact, its result and version need to be documented without silently approving the other destinations.

Our blank worksheet separates the source passage, source version, derived artifact, transformation, destination reference, inspection scope, action decision and unresolved destinations. It uses generic references rather than asking for public filenames or research quotations. The supplied example retains pending decisions even though its relationships are fully inspectable. Successful enumeration is the beginning of review, not proof of completion.

## How can I reproduce these observations?

Download the [standalone runner](/data/qualitative-transcript-derived-copies-reproduce.cjs) and compare its output with the [fictional example JSON](/data/qualitative-transcript-derived-copies-example.json). Node uses its built-in assertion module to check the supplied descendants, literal matches, unrelated control, unknown provenance, passage boundary and cycle handling. The runner embeds its own invented inputs and never scans your filesystem.

This is a small object-level demonstration. It does not test Word, a qualitative analysis package, cloud synchronization, hidden document metadata, backups, screenshots or deletion recovery. It measures no transcription accuracy, performance or real-world completeness. Browser download and keyboard behavior require their own checks; passing this fixture cannot establish those results.

## How does this differ from correcting a quotation?

The [transcript correction exercise](/qualitative-transcript-corrections) locates old quotations in a proposed new text so a reviewer can consider carrying codes forward. Here the working question is which independently stored descendants need inspection after a passage is omitted. A transformed summary may need attention even when there is no exact quotation to relocate. Both tasks benefit from version references, but their decisions and completion criteria differ.

The [search boundary guide](/qualitative-transcript-search-limits) also explains why zero literal matches cannot settle a broader research claim. Here the supplied dependency record adds another source of leads. Neither text search nor a dependency record proves that an inventory includes every destination.

![Keep known descendants, unknown destinations and completed actions separate](/assets/research-derived-copies/02-wide-v2.svg)

Original fictional COPY-R29. Every action decision in the downloadable example remains pending.

## Does InstaScript update copies I already downloaded?

No. InstaScript creates local exports from the current edited transcript. It does not maintain a research project inventory, follow copied passages into notes, update previously downloaded files or verify their removal. Supported local media are decoded and transcribed in the browser using the current English-only speech workflow; browser decoding support and the 100 MB limit still apply. The first use downloads model resources. This worksheet is a public fictional download, not an upload or a saved project history. See the [privacy policy](/privacy) for the separate server behavior of public-link tools.
