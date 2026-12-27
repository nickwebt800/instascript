# Does Equal Word Error Rate Mean Equal Research Transcript Quality?

Canonical: <https://instascript.app/qualitative-transcript-word-error-rate>

No. Equal word error rate (WER) means equal normalized edit counts under the stated comparison rules; it does not mean equal consequences for a research interpretation. For qualitative research transcription, retain the reference, token rules, passage-level differences and review decisions alongside a score. A pooled score can also hide where the differences occur.

[Download scoring-review worksheet (CSV)](/data/qualitative-transcript-word-error-rate-worksheet.csv)

This is a fictional text-comparison exercise, not a speech-recognition benchmark. No participant, recording, generated transcript or listening check is involved. The page provides a downloadable practice script and worksheet; it adds no accuracy-scoring feature to InstaScript.

## What the score measures

WER divides the minimum number of word substitutions, deletions and insertions by the number of reference words. The unit-cost comparison counts each operation equally. It needs a specified reference and a way to divide text into words. A reference is a comparison input, not automatically a verified account of a recording. Agreement with a mistaken reference can still receive a zero score.

The [University of Melbourne explanation](https://www.unimelb.edu.au/accessibility/automatic-speech-recognition/accuracy) describes the formula and the equal weighting of errors. Its discussion supports this metric boundary; it does not provide a quality threshold for this research practice. We do not convert WER into a universal approval percentage or claim that a particular score is sufficient for coding an interview.

## Our equal-score control: locate the missing word

SCORE-R39 starts with this authored ten-word reference: well i did not enjoy the long journey home yesterday. The lowercase words and lack of punctuation are intentional. They keep this control about deletion rather than capitalization or punctuation. The reference has no recording behind it and is not presented as a statement made by a participant.

Candidate A is i did not enjoy the long journey home yesterday. Candidate B is well i did enjoy the long journey home yesterday. Each candidate removes one word and leaves nine. Our executed minimum-edit calculation returns one deletion divided by ten reference tokens for both: 10% WER. The exact-copy control returns zero. The calculation has no field for what the removed word means.

For this exercise, the author identifies B as losing the written negation and changing the proposition relative to the reference. That interpretation is an authored teaching judgment. The algorithm does not recognize a proposition or decide which version represents speech. A also changes the reference; removing well might matter under an interaction-focused method. Calling A acceptable merely because B looks more consequential would exceed the evidence.

![Equal edit counts can remove different words](/assets/research-word-error-rate/01-wide.svg)

The useful record contains both candidates, their common reference, their identical score and the different locations of the deletion. A single quality label would discard the distinction we constructed. In a permitted real project, review the relevant recording and context under the chosen transcription convention before deciding what an edit supports. Leave that review pending when the source is unavailable.

## Our aggregation control: one pooled number, two passages

The second construction uses two invented passages. The short reference is i did not agree, with four tokens; its candidate is i did agree. The long reference is we discussed the route and the timetable before walking back to the station together after lunch, with sixteen tokens; its candidate is an exact copy. The short passage has one edit out of four, or 25% WER. The long passage has zero out of sixteen.

Pooling their edit counts and reference-token counts yields one divided by twenty, or 5%. Taking the unweighted arithmetic mean of the two passage rates instead yields 12.5%. Both calculations are reproducible, but they answer different aggregation questions. The pooled number weights these passages by reference length. It does not mean that each passage, each interview or each participant has a 5% error rate.

These are two constructed passages, not two sampled interviews or an estimate of model performance. We deliberately place the single difference in the shorter passage to make the weighting visible. No claim about prevalence follows. If a report gives one corpus score, retain its denominator, included material and per-source results so that readers can see what the aggregate combines.

## Our normalization control: keep the rules with the result

A third control compares reference tokens We and agreed. against candidate tokens we and agreed (without a period). The exercise splits only on whitespace and compares tokens case-sensitively, retaining punctuation. Both reference tokens therefore differ and the raw score is two edits out of two. A separate declared preprocessing step lowercases both strings and removes periods; comparing those derived strings returns zero edits. The source strings remain in the saved record.

This is a deliberately small illustration of a scoring convention, not an argument for that particular preprocessing rule. Removing punctuation can hide distinctions relevant to a study. Record precisely what was transformed, and use the same stated pipeline when comparing systems. A score change after preprocessing does not show that a speech recognizer improved; here no recognizer ran at all.

![Keep scoring rules, aggregation and interpretation separate](/assets/research-word-error-rate/02-wide.svg)

## Our worksheet and reproduction boundary

Keep one row per reference and candidate version. Record safe document identifiers, the token rule, denominator, edit count, aggregation scope and resulting score. Separate meaning review, listening review and the final decision. Our blank row leaves the numeric and decision fields pending and explicitly marks listening as not performed. A script result should not silently complete those fields for a real interview.

Download the [Python exercise](/data/qualitative-transcript-word-error-rate-reproduce.py) and [saved output](/data/qualitative-transcript-word-error-rate-example.json). Python 3 runs the embedded strings using standard-library modules. Twenty-one assertions check the equal-score pair, exact copy, aggregation arithmetic, normalization, simple insertion/deletion/substitution controls and rejection of an empty reference. It reads no external files and makes no network request. Compare the printed JSON with the supplied output.

The script reports minimum edit distance rather than a unique word alignment or an operation-by-operation diagnostic. Some sequences can admit tied alignments. Its tests establish these supplied constructions, not compatibility with another scoring package, transcription accuracy, speaker identity or a validated semantic score. Empty-reference WER is rejected here; another scorer's convention must be documented separately.

## Sources and related review tasks

The [FQS interview-transcription study abstract](https://www.qualitative-research.net/index.php/fqs/article/view/4129) recommends reviewing transcript text. We read its public abstract for that point and do not transfer its tool findings to InstaScript. The [Harvard recording guide](https://guides.library.harvard.edu/c.php?g=796889&p=10476360) relates transcription choices to research method. The [ATLAS.ti documentation guide](https://atlasti.com/research-hub/data-documentation-qualitative-research) describes retaining processing information. These are existing principles; our contribution is the inspectable equal-score, aggregation and normalization construction.

Use the [software test worksheet](/qualitative-transcription-software-test) to plan route-specific checks. Use the [quotation-omission guide](/qualitative-quote-omissions) when reviewing a shortened quotation. That guide tracks omitted spans; this page records how scoring rules and denominators can conceal different comparison outcomes. Neither supplies a universal threshold for approving research evidence.

## InstaScript boundaries

[Audio to Text](/audio-to-text) makes editable English drafts from browser-decodable local media up to 100 MB. MP3, WAV, M4A, OGG, MP4, MOV and WebM support depends on actual browser decoding. First use loads language-check and English recognition resources; cached resources can still require initialization. This companion does not add automated meaning checks, WER evaluation or certified transcripts.

Local files and subtitle edits stay in the browser. Public Instagram lookup uses servers and possible fallback services. Separate YouTube tools retrieve existing caption tracks; successful queries may be cached for one hour. See [privacy](/privacy) for those distinct routes. Use only the invented strings for public practice, and keep private study material within its approved environment.

## A confidence review list is a different record

A low-score word list records selected output words. It cannot select a passage with no output row, and it does not document which recording intervals were checked. The separate fictional confidence practice keeps triage and completeness review distinct; it adds no confidence filter or omission detector to InstaScript.

[Inspect the confidence-review counterexample](/qualitative-confidence-review-omissions)

![Separate selected-word review from checked recording intervals](/assets/research-confidence/02-narrow.svg)

Authored fictional CONF-R52; no recording or listening.
