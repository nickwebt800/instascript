# When a Research Transcription Convention Changes Midstudy

Canonical: <https://instascript.app/qualitative-transcription-convention-change>

Do not relabel an older transcript as meeting a new convention simply because the project specification changed. Keep the old convention version, identify the newly required details, and record which passages need new source review. A label change supplies no evidence that previously omitted details were recovered.

[Download the convention-change worksheet (CSV)](/data/qualitative-transcription-convention-change-worksheet.csv)

## What changed: the text, the specification or the review?

For qualitative research transcription, a convention states what a transcript should retain and how it should represent it. A project may initially permit removal of isolated fillers, then later decide that those details matter. That decision changes the required record. It does not put omitted words back into an earlier file or establish that they never occurred. Distinguish a revised specification from an edited transcript and from an actually completed source review.

[Harvard Library's recording guide](https://guides.library.harvard.edu/c.php?g=796889&p=10476360) connects transcription decisions to the study's methodological approach. [ATLAS.ti's formatting guide](https://atlasti.com/guides/interview-analysis-guide/transcription-formatting) discusses consistent structure and the detail retained in transcripts. Those general principles already exist. Our contribution is the invented convention-version migration exercise below, with inspectable requirements and deliberately unresolved work. It is a recordkeeping aid, not a validated research protocol.

## Our fictional exercise: a new requirement is not recovered evidence

Every document, convention and review entry in SPEC-R32 is authored fiction. No participant, recording, recognizer run or listening review exists. The Python runner compares declared requirement sets and previously documented review scope. It does not inspect speech or decide whether a real transcript complies with a study method. Its assertions check the exercise's decision rule, not research quality.

Our invented convention C1 requires retained substantive wording and speaker labels. C2 adds two requirements: isolated filler retention and restart retention. These are the exercise's own definitions; the identifiers are not industry standards. A real study would need to define its own categories, permitted sources, notation and review method. We do not impose C2 as the correct approach for all qualitative research.

The fictional document A has the displayed text I filed the form. Its recorded review scope covers wording and speaker labels under C1. Document B displays Um, I filed the form. Its scope covers those two categories plus fillers. Document C displays I, I filed the form. Its scope covers wording, speaker labels and restarts. Document D displays I filed the form and has no documented review scope. The apparent fluency or detail of these strings does not expand the recorded scope.

![The convention version changes before the review evidence changes](/assets/research-convention-change/01-wide.svg)

The runner computes required categories minus documented review categories. For A, fillers and restarts remain pending. For B, restart review remains pending even though a filler appears in the text. For C, filler review remains pending even though a restart appears. For D, all four categories remain pending. The presence of one visible example is not a declaration that a reviewer searched for every required feature across a document.

The output names pending categories, not missing spoken words. That distinction matters: a category can be pending because nobody documented a review for it, even if the current text happens to contain everything a later reviewer would retain. Conversely, declaring a category in a ledger cannot prove that the actual review was accurate. We intentionally leave both source truth and reviewer performance unmeasured.

## Our negative control: changing a label changes no review scope

The runner copies document A and changes only its convention label from C1 to C2. The pending categories remain fillers and restarts. Its text and scope are identical. This is the central counterexample: a metadata edit is not evidence of the work needed to support a changed methods claim. Keep the old file and the old specification rather than rewriting their history to make them look uniform.

A second control adds filler review to a separate copy's declared scope. Only restarts then remain pending. This operation is explicitly hypothetical and is not saved as a completed human review. A real record should add such an entry only after the permitted source was actually inspected under the stated procedure. An assertion about a set operation cannot authorize a person to complete an empty review checkbox.

The runner also checks the earlier target C1. Under that narrower target, A's declared categories have no pending difference. That result means only that the exercise's scope set includes C1's requirements. It does not certify the words, the speaker labels, the underlying source or permission to use a quotation. Keep the target version attached to the result so that an old decision is not mistaken for a new one.

## Our worksheet: plan the migration without inventing completion

Use one row per document version and target convention. Record a project-safe reference, existing convention, target convention, newly required categories, previously documented scope, pending categories and the next permitted action. Keep source availability and review outcome separate. A source can be available but unreviewed; an unavailable source cannot be replaced with a plausible sentence written from memory.

For A, a defensible plan says: retain A V1 under C1, assess filler and restart requirements for C2, and arrange source review if permitted. It does not say the displayed sentence lacked a hesitation, and it does not add Um because the exercise's other document contains it. Each transcript needs its own supporting evidence. Avoid copying a completion entry across a group of files merely because their layouts match.

![Keep the original convention, target requirements and pending review separate](/assets/research-convention-change/02-wide.svg)

If the source cannot be obtained or its use is not permitted, record that limitation and decide under the actual study procedure whether the older transcript remains suitable for the intended analysis. Do not manufacture detail to make a collection appear consistent. This guide does not determine consent, retention duties or the adequacy of a research method. It supplies a transparent place to record the decision that the responsible project makes.

## How can I reproduce this exercise?

Download the [Python runner](/data/qualitative-transcription-convention-change-reproduce.py) and [saved fixture and output](/data/qualitative-transcription-convention-change-example.json). Run the runner with Python 3; it uses the standard library and makes no network requests. The output embeds the invented conventions, four documents and the pending-category results. Compare it with the saved JSON. No recording or private transcript is needed.

This exercise differs from [correcting a transcript passage](/qualitative-transcript-corrections): the change begins in the required specification, not in a discovered wording error. It differs from [wording versus speaker review](/qualitative-review-purposes): the question is whether a previous scope still supports a newly defined target. The [verbatim guide](/verbatim-transcription) helps define a convention initially; this worksheet documents what to revisit when that convention changes later.

## What can InstaScript do here?

This is a manual companion guide. There is no convention migration engine, compliance certification or automatic restoration of fillers and restarts. [Audio to Text](/audio-to-text) provides editable English drafts from browser-decodable local media up to 100 MB. MP3, WAV, M4A, OGG, MP4, MOV and WebM depend on browser decoding. First use downloads language-check and English recognition models; cached resources may still need initialization. A fluent draft still requires review appropriate to the intended record.

Local media and edits stay in the browser; these public worksheets download without uploading a research file. Public Instagram fetching uses servers. YouTube tools retrieve existing captions and may cache successful queries for one hour. See [privacy](/privacy) for the separate routes and public-page analytics. Keep real participant details and restricted source locations out of public practice files.

## Questions before adopting a new convention

**Does an empty pending list certify the transcript?** No. It describes only the declared set difference in the exercise. The runner does not evaluate source truth or review quality.

**Should all studies retain fillers and restarts?** This exercise makes no universal prescription. Define the required record in relation to the actual study method.

**Can I recover omitted detail from the cleaner text alone?** The displayed sentence does not establish what was omitted. Use an appropriate retained source when permitted, or keep the limitation unresolved.
