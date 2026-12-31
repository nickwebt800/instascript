# Can a Speaker Summary Omit Unassigned Transcript Turns?

Canonical: <https://instascript.app/qualitative-speaker-group-omissions>

Yes. A grouped summary can exclude existing transcript turns when their grouping key is missing. In our pandas example, the default dropna=True omits two None-labeled turns; dropna=False retains them. Keep a per-turn membership ledger, and leave speaker identity unresolved. An empty-string label behaves differently in this tested input.

[Download membership worksheet](/data/qualitative-speaker-group-worksheet.txt) · [Inspect the five-turn practice](#practice)

## Why existing words can disappear from a derived summary

A transcript and a grouped summary are different records. For qualitative research transcription, the summary may be a later working view assembled from an export. A passage can remain intact in the source while a grouping operation leaves it outside every displayed group. Investigate that transformation before treating an absent summary entry as absent speech or an absent theme.

This guide tests one named mechanism: pandas grouping by a single speaker field with missing values. It is not a trial of an interview-analysis application. There is no recording, participant, recognition run, human listening session or identification test. Every turn and label below was authored for teaching. The code reads only its embedded fictional rows and makes no network request.

Retaining unassigned turns also differs from assigning their speaker. A missing-value bucket can preserve material for later review while saying nothing about whether its passages came from one person, several people or a mistaken label. Keep that unresolved relationship visible rather than converting a convenient output group into a participant.

## Our five-turn experiment: inspect every member

GROUP-R55 constructs an in-memory DataFrame with dtype=object. T01 has label A and the invented sentence The side door was open. T02 has Python None and The ramp was blocked. T03 has label B and I waited near the gate. T04 has None and The bell did not ring. T05 has the empty string and The notice was small. These are source rows, not excerpts from interviews.

With sort=False and dropna=True, grouping the speaker column and aggregating lists of turn IDs retains T01, T03 and T05. T02 and T04 have no membership in that output. Omitting the dropna argument gives the same result in our executed control. All five source rows and their wording remain unchanged after the operation.

Repeating the grouping with dropna=False retains T01 through T05 exactly once. T02 and T04 appear together under the missing key. The empty-string group still contains T05 separately. The change restores membership for this fixture; it neither repairs a speaker assignment nor demonstrates that the source transcript is complete.

Executed with Python 3.13.15 and pandas 3.1.2, the downloadable script passes 16 checks. The saved JSON includes the construction, both group lists, raw source rows, a per-turn ledger and each named check. Compare the actual IDs with the declared eligible set. The totals three and five describe only this authored example, not a loss rate in research software.

![Existing turns and actual group membership](/assets/research-speaker-groups/01-membership.svg)

## A visually blank label is not a sufficient diagnosis

Our two None values satisfy pandas isna; the empty string does not. That distinction is visible in the saved ledger and explains why T05 survives the default grouping even though its label would look blank in many displays. Do not generalize the result to every blank-looking cell. Spaces, text markers and imported missing values can have different representations.

This experiment does not read CSV, Excel or a qualitative-software export. An importer can change which values become missing, and different dtypes or multiple grouping fields require their own controls. Record the actual construction or import route, software version, field type and missing-value test before changing a setting. Test a permitted non-sensitive fixture on the real destination when that destination matters.

Leaving an empty-string group visible does not establish a valid speaker assignment either. In our worksheet T05 stays unresolved alongside T02 and T04, despite their different grouping behavior. Display membership and interpretation are separate checks. Filling all three labels with a person reference would make an unsupported identity decision.

## Our reconciliation controls: a total can pass while membership fails

The runner checks the exact omitted set, both retained-ID lists, the missing bucket, the separate empty-string group and the unchanged source. It sums group sizes as an additional accounting check, rather than counting a potentially missing text field. It also verifies that the retained IDs contain no duplicates. These checks make the declared transformation inspectable.

A separate deliberately wrong list has five entries but substitutes T99 for T05. Its length matches the source total while its membership fails. This is an authored negative control, not an observed software error. A report that says five before and five after would miss that swap. Reconcile missing, unexpected and repeated IDs with stable versioned source references.

Define the eligible set before running the comparison. Some projects intentionally exclude particular material under a documented method; retaining every source row is not a universal analytical rule. Our declared eligible set is all five fictional turns. For a real task, record intentional exclusions separately so that a technical omission cannot silently become a methodological decision.

## Use the manual worksheet at the handoff

Start with a safe transcript reference, its version and the expected eligible turn IDs. Record the grouping fields, software and version, import route, dtype and exact settings. Beside each source turn, retain the raw key representation, missing-value result, actual output membership and exclusion reason. Keep a source locator for material that needs further speaker review.

For T02, enter None, NoneType, missing=True, excluded under dropna=True and retained under dropna=False. Its speaker state remains unresolved in both outputs. T04 has the same grouping history, but that shared history supplies no identity link. For T05, enter an empty string, str and missing=False; retain its unresolved assignment even though grouping includes it.

Store the original export separately from the derived summary. Keep the exact transformation or query with its saved output, and document the next permitted action for every exception. A reviewer may need the approved source and surrounding context before deciding a label. Do not place private recording paths, names, research transcripts or identity keys in a public worksheet or this site.

The worksheet is a downloadable text file and is also readable on this page. It does not submit a project, store data or automatically discover missing turns. Adapt its fields to the study method and actual access arrangements. A passing fixture cannot authenticate a reference, verify consent or certify research quality.

![Keep membership and unresolved identity separate](/assets/research-speaker-groups/02-ledger.svg)

## How this differs from our adjacent guides

The speaker-label scope guide addresses whether local labels identify the same person across interviews. The counting-units guide already warns that joins can multiply or drop rows and that matching totals are insufficient. This experiment isolates a later grouping-key exclusion without any join. Its additional material is an executed missing-key versus empty-string control and per-turn membership ledger.

The empty-answer-cell guide concerns different histories behind a visible empty matrix cell. Here two existing source rows disappear from a derived group listing. The confidence-review guide concerns words absent from recognition output; all five passages already exist in this source. These different failure locations require different evidence, even though each benefits from retained provenance.

## Sources and product boundaries

The pandas groupby documentation specifies the missing-key option; its isna documentation distinguishes missing values from empty strings. Those sources describe pandas, not InstaScript. ATLAS.ti discusses documenting source preparation and transformations; Harvard Library connects transcription choices to method and manual revision. Bailey’s Oxford article discusses interpretive choices in representing recordings. Our contribution is the executed fixture and worksheet, not the invention of documentation.

InstaScript prepares editable English speech drafts from local media the browser can decode, up to 100 MB. First use loads language-check and English-recognition resources; cached resources can still require initialization. This guide adds no speaker diarization, participant registry, table-grouping engine or automatic summary to the product.

Local file processing and subtitle edits stay in the browser. Public Instagram URL fetching involves servers and possible fallback services. YouTube tools read existing captions, and successful lookups may be cached for one hour. Read the privacy explanation for these routes before choosing permitted material. No user research audio or private transcript was used here.

## Read sources and reproduce the exercise

- [Run the Python exercise](/data/qualitative-speaker-group-reproduce.py)
- [Inspect the executed JSON](/data/qualitative-speaker-group-example.json)
- [pandas groupby reference](https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.groupby.html)
- [pandas missing-value reference](https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.isna.html)
- [ATLAS.ti data documentation](https://atlasti.com/research-hub/data-documentation-qualitative-research)
- [Harvard recording and transcription](https://guides.library.harvard.edu/c.php?g=796889&p=10476360)
- [Oxford transcription decisions](https://academic.oup.com/fampra/article/25/2/127/497632)
- [Speaker-label scope](/qualitative-speaker-label-scope)
- [Counting units and joins](/qualitative-transcript-counting-units)
- [Empty answer cells](/qualitative-empty-answer-cells)
- [Confidence review omissions](/qualitative-confidence-review-omissions)
- [Privacy explanation](/privacy)

## Blank manual worksheet

```text
GROUP-R55 MANUAL GROUP-MEMBERSHIP WORKSHEET
Authored fictional practice. No participants, recording or listening.

Safe source reference / transcript version:
Expected eligible source turn IDs (declare before grouping):
Software/version / input route / dtype:
Grouping fields / dropna setting / other exclusions:
Raw key value and type for each turn:
Actual missing-value predicate result:
Actual included turn IDs / missing IDs / unexpected IDs:
Reason for each exclusion / next permitted action:
Source locator for each unresolved speaker assignment:
Speaker decision and basis (unknown remains unresolved):
Query or transformation / retained output reference:
Actually performed method / date:

Practice, dtype=object, single speaker key:
T01 A        included with dropna=True and False
T02 None     excluded with True; retained with False; unresolved
T03 B        included with True and False
T04 None     excluded with True; retained with False; unresolved
T05 ''       included with True and False; unresolved
None is NA here; empty string is not. Neither implies a participant.
Expected IDs T01,T02,T03,T04,T05. Compare membership, not only totals.
Keep private source paths and identity keys in approved project storage.
```
