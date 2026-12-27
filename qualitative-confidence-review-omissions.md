# Can Low-Confidence Word Review Miss an Interview Passage?

Canonical: <https://instascript.app/qualitative-confidence-review-omissions>

Yes. A filter over recognized words can flag only words that exist in its input. A passage omitted from that output has no row for the filter to select. Keep confidence-based triage separate from checking the permitted recording for missing speech.

[Download the manual worksheet](/data/qualitative-confidence-review-worksheet.txt)

### Read worksheet on this page

```text
CONF-R52 MANUAL CONFIDENCE-REVIEW WORKSHEET
Authored fiction. No recording or listening performed.

Safe source reference/version:
Recognition route/model (if known):
Score definition/source (unknown stays unknown):
Scored unit and aggregation:
Selection operator/threshold:
Emitted rows:
Selected rows:
Excluded or unavailable material:
Actually reviewed recording intervals:
Actual method/reviewer/date (only if performed):
Unresolved omissions:
Next permitted action:

Practice A: three rows; zero selected; supplied reference matches.
Practice B: same three rows; zero selected; four authored words absent.
Listening for both: NOT PERFORMED.
```

## What an output-word filter can see

For qualitative research transcription, confidence can be a signal supplied by a particular recognition service. Its definition, scale and availability belong to that service and model. A word score does not itself record a listening check. Before using a threshold, establish exactly which output objects receive scores and which material the resulting review list can represent.

This guide studies one deliberately limited rule: select emitted word rows whose supplied score is below a chosen threshold. It does not evaluate every possible review system. A workflow might also inspect recordings, silence intervals, rejected segments or model-specific diagnostics. Those additional routes need their own evidence; they are not supplied by the word filter examined here.

Our materials are authored fiction. There is no participant, recording, recognition run, observed confidence distribution or accuracy measurement. The scores below are invented inputs for a logical counterexample, not values returned by InstaScript or any named provider.

## Our two-reference control: the same three scored words

CONF-R52 supplies three output rows: we, waited, outside. Each row receives the invented score 0.99. The practice filter selects scores strictly below 0.80, so it produces an empty review list. The mean over the three supplied scores is 0.99. Both values describe only these authored output rows.

Reference A is the invented text we waited outside. Reference B is the invented text we waited outside the bell never rang. The latter contains a second four-word passage that has no row in the output. These are alternative teaching references, not rival human transcriptions of an actual interview. The exercise supplies their wording directly.

Keep the output and all three scores unchanged when switching between A and B. The filter returns the same empty list in both cases, because its inputs have not changed. Against B, none of the four missing words can enter that list. Raising the cutoff to 1.00 selects all three emitted rows, but still creates no row for the absent passage.

The important failure is a missing review target, not an incorrectly calculated average. An empty low-score list is compatible with this authored omission. A real workflow that checks only the selected word rows would need another route to encounter such a passage. Our fixture does not show how frequently that happens, which model causes it, or how a reviewer would perform.

![A missing passage has no word row](/assets/research-confidence/01-narrow.svg)

Authored fiction CONF-R52; no recording or listening.

## Our controls: distinguish a warning list from completeness

The runner changes the score of waited to 0.40 in a separate copy. The filter now flags that emitted word. This positive control shows that the selection rule can identify a supplied low score. It does not recover the absent passage from Reference B. A useful warning list and an incomplete coverage claim can therefore coexist within the same construction.

A boundary control sets one supplied score to exactly 0.80. The declared strict comparison leaves that row unselected. A different application might use an inclusive comparison or a different score range. Preserve the exact operator and the provider definition before comparing review lists; our threshold is an arbitrary teaching value, not a recommended research cutoff.

Another control gives the filter no output rows. It returns no selected rows, while the separate average function refuses to invent a mean for the empty input. Empty output must not become a report of perfect confidence or completed review. The code also refuses a missing score, an out-of-range fixture score and an invalid threshold. Those refusals belong to this teaching format; they do not describe an external API.

The script checks that Reference A is an exact token match and that B has four additional words. It reports reference and output lengths instead of estimating a missing passage from scores. An independently supplied reference makes this difference inspectable. Without it or a permitted recording check, the word table alone cannot determine which of our two reference histories applies.

## Our manual handoff worksheet

Record a safe source reference and version, recognition route and model where known, the actual score definition, the scored unit, selection operator, threshold, emitted-row count and flagged-row count. Leave a definition unknown when it cannot be read. Do not silently translate a log score or a provider-specific quantity into a percentage.

Keep the recording-review scope in a separate field. State which intervals were actually checked for missing speech, by what method and with what unresolved items. A threshold-generated list is a triage record; a recording-review record documents a different action. Neither should fill the other automatically. Use the partial-review worksheet when intervals remain deliberately unchecked.

For the fictional B card, write three emitted rows, zero flagged rows under the 0.80 rule, and four words supplied only by the authored reference. Listening stays not performed. For A, record the same filter result and an exact supplied-text match. This paired handoff prevents the empty warning list from being used as evidence that both references were completely represented.

Before sharing, retain the original output alongside the selected list and state the exclusions. Keep private recordings and transcripts in the study-approved environment. This public worksheet requires no study material and supplies no confidential storage, participant permission, automatic omission detector or research approval.

![Keep two review records](/assets/research-confidence/02-narrow.svg)

Authored fiction CONF-R52; no recording or listening.

## Sources, scope and related decisions

Google Cloud documents confidence and reference-based word error rate as different quantities. Medallia describes the meaning and aggregation of confidence for its Voci products. Those descriptions support checking the actual provider definition; they do not establish that our invented scores are calibrated or representative. No service is being compared on performance here.

ATLAS.ti discusses documenting data preparation and transformations. Harvard Library connects transcription to study method and describes manual revision of automatic text. Bailey’s Oxford article also discusses repeated listening and decisions about what a transcript represents. Checking a recording and documenting transcription choices are therefore already covered by these sources. The additional material here is the inspectable two-reference filter counterexample, the strict-boundary and empty-input controls, and the handoff worksheet. We do not claim that every page on those domains lacks confidence guidance.

The existing word-error-rate practice concerns differences relative to a supplied reference. This exercise concerns which items a confidence-based selection rule can place on a review list before a completeness check. The partial-review guide records intervals actually reviewed; neither guide turns a word score into evidence that a recording was checked.

## InstaScript boundaries

InstaScript prepares editable English speech drafts from local audio or video that the browser can decode, up to 100 MB. First use loads language-check and English-recognition resources; cached resources may still need initialization. This practice adds no word-confidence display, confidence threshold, omission detector or automatic transcript certification to the product.

Local file processing and subtitle edits stay in the browser. Public Instagram URL fetching involves servers and possible fallback services. YouTube tools read existing captions; successful lookup responses may be cached for one hour. Consult the privacy explanation for those separate routes. No research audio or private transcript was used to produce this practice.

- [Run the fictional Python exercise](/data/qualitative-confidence-review-reproduce.py)
- [Inspect the saved output](/data/qualitative-confidence-review-example.json)
- [Google Cloud: accuracy and confidence](https://docs.cloud.google.com/speech-to-text/docs/v1/speech-accuracy)
- [Medallia: Voci confidence scores](https://docs.medallia.com/en/voci/voci-asr/asr-capabilities-and-features/audio-data-and-accuracy/confidence-scores)
- [ATLAS.ti: data documentation](https://atlasti.com/research-hub/data-documentation-qualitative-research)
- [Harvard: recording and transcription](https://guides.library.harvard.edu/c.php?g=796889&p=10476360)
- [Word-error-rate practice](https://instascript.app/qualitative-transcript-word-error-rate)
- [Partial-review scope](https://instascript.app/qualitative-review-scope)
- [Privacy](https://instascript.app/privacy)

- [Oxford: transcription decisions and repeated listening](https://academic.oup.com/fampra/article/25/2/127/497632)
