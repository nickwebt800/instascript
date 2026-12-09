# Can Interview Timestamps Drift After the Start Is Aligned?

Canonical: <https://instascript.app/qualitative-recording-clock-drift>

Yes. Aligning one point removes a starting offset, but it cannot establish that two recording clocks advance at the same rate. Keep each file's local timestamps, check separated corresponding moments, and record any proposed mapping with its limits. A matching start alone does not validate later transcript citations.

[Download clock review worksheet](/data/qualitative-recording-clock-drift-worksheet.csv)

This qualitative research transcription companion offers fictional clock arithmetic and a manual review worksheet. It does not measure a recorder, align audio or modify transcript times. No interview, participant, recording, listening check or speech-recognition run was used.

## Why a starting match is only one check

A transcript can point correctly near the beginning of one recording while directing a reviewer to a different moment later in another file. A fixed offset describes a difference in origins. A rate difference describes how the separation changes with elapsed time. They require different checks, even when both files display seconds and have the same nominal sample-rate label.

[SPARK Microsystems' technical documentation](https://www.sparkmicro.com/sdk-docs/sources/core/audio/processing_stage/cdc.html) explains that nominally equal audio clocks can have different effective sampling rates. That source concerns a wireless audio system; it does not measure interview recorders or validate our practice. [ATLAS.ti's documentation guide](https://atlasti.com/research-hub/data-documentation-qualitative-research) already covers recording transformations, while [Harvard's recording guide](https://guides.library.harvard.edu/c.php?g=796889&p=10476360) connects transcription choices to method. Our narrower addition is the inspectable counterexample below.

## Our fictional clocks: one offset, a growing error

DRIFT-R42 is entirely authored teaching material. We name B/V1 as the local recording clock and A/V1 as the reference clock. These are invented references, not actual files. We declare two corresponding coordinates: B second 0 corresponds to A second 5; B second 3600 corresponds to A second 3605.72. Their correspondence is supplied by the author, not discovered by listening or waveform analysis.

First use a fixed offset: add 5 seconds to every B time. The first declared point maps exactly. At B second 3600, that rule gives A second 3605. The second supplied coordinate is 3605.72, so the difference is 0.72 seconds. Passing the first point has not established the second. The value is a consequence of our chosen numbers, not a typical recorder error or an estimate of your equipment.

![A matched beginning can coexist with a later timestamp difference](/assets/research-clock-drift/01-wide.svg)

The separation grows by 0.72 seconds across 3600 local seconds in this fixture. At the authored midpoint, B second 1800 corresponds to A second 1805.36. The offset-only rule gives 1805, missing by 0.36 seconds. The exercise therefore has three different observations to retain: the first match, the later mismatch and the independent midpoint comparison. Do not replace the individual coordinates with a single statement that the files are synchronized.

For this constructed linear case, a two-point rule is A time = 1.0002 times B time + 5. The scale comes from dividing the reference span, 3600.72, by the local span, 3600. The intercept is 5. This formula maps the endpoints by construction. Its agreement with the supplied midpoint is an additional arithmetic check, although all three coordinates remain invented.

Keep both ends when mapping a passage. For B seconds 1200 through 1202, this declared rule yields A seconds 1205.24 through 1207.2404. The mapped interval lasts 2.0004 seconds. Adding a fixed number to both bounds would preserve a two-second duration instead. These extra decimal places make the difference inspectable; they do not imply that any real speech boundary was located to that precision.

## Our held-out control: two fitted points can hide a bend

Now retain exactly the same endpoints but replace the midpoint reference coordinate with 1805.60. Do not use that third point to fit the two-point rule. The formula still predicts 1805.36 there, leaving a residual of 0.24 seconds. Both fitted endpoints pass while the independent check disagrees. A line through two points cannot establish that every intervening moment follows that line.

Our practice declares a tolerance of 0.05 seconds solely to demonstrate a decision. The 0.24-second residual exceeds it, so this control is marked unsuitable for the declared rule. The threshold is invented for this exercise. It is not a research standard, an application default or a recommendation for acceptable citation error. A real project must decide what its task requires and how the observations were obtained.

![Check a separate point instead of certifying a line from its fitted endpoints](/assets/research-clock-drift/02-wide.svg)

The mismatch does not diagnose its cause. In a real workflow, cuts, variable clock behavior, incorrect event matching or a different file version could require investigation. The fixture contains no acoustic evidence to choose among those possibilities. It only disproves the inference that two passing endpoints establish an adequate mapping throughout the interval.

Our runner refuses coordinates outside the two-anchor span and refuses B/V2 when only B/V1 is declared. It also rejects repeated or reversed local anchor coordinates and a nonpositive scale. These are explicit conservative boundaries of the teaching code. They do not authenticate file versions, protect access or identify an undocumented edit. Leave an unsupported mapping pending instead of extending a tidy formula beyond the information supplied.

## Our worksheet: preserve the original locators

Use the [clock review worksheet](/data/qualitative-recording-clock-drift-worksheet.csv) in approved project storage. Record both recording references and versions, the local and reference coordinates, the basis for each proposed correspondence, which points fitted the rule, which point checked it, residuals, the declared acceptance condition and the decision. Keep original transcript times alongside any proposed mapped values.

For a real check, use permitted material and a documented way to establish corresponding moments. Inspect separated locations rather than relying only on a common beginning. Record observation uncertainty and access limits; distinguish a point used to calculate a model from a point reserved to test it. A passing checkpoint does not certify every uninspected moment, and matching clocks does not verify transcript wording or speaker identity.

If a check disagrees, hold the affected cross-file citation and investigate the source relationship. Preserve the original files and the failed result. Do not silently shift every transcript row, infer a missing anchor from similar words or overwrite source times with proposed coordinates. This worksheet is a manual record, not an automatic correction or approval service.

## Reproduce the twenty checks

Download the [Python runner](/data/qualitative-recording-clock-drift-reproduce.py) and [saved output](/data/qualitative-recording-clock-drift-example.json). Run the Python file with Python 3. It uses standard-library rational arithmetic and embedded coordinates, takes no study-file path and makes no network request. Twenty assertions cover the offset error, scale, passage bounds, midpoint controls and refusal cases. The saved JSON lists each check.

These are component checks of declared arithmetic, not measurements of drift, audio synchronization, transcription accuracy or processing speed. The [overlapping-recordings guide](/qualitative-recording-overlap) handles unchanged-speed segments and a fixed offset. The [edited-recording guide](/qualitative-edited-recording-timestamps) handles documented cuts. This exercise adds a rate term and an independent-point failure control; neither existing mapping should silently be reused for that different assumption.

## InstaScript boundaries

[Audio to Text](/audio-to-text) makes editable English drafts from browser-decodable local media up to 100 MB. Support for MP3, WAV, M4A, OGG, MP4, MOV and WebM depends on actual browser decoding. First use loads language-check and English-recognition resources; cached resources can still require initialization. InstaScript does not estimate clock drift, synchronize recordings or certify research timestamps.

Local files and subtitle edits stay in the browser. Public Instagram URL fetching involves servers and possible fallback services. YouTube tools read existing captions; successful queries may be cached for one hour. See the [privacy policy](/privacy). This article's practice downloads require no research recording or private transcript.
