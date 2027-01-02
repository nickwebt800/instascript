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

## Can a grouped table show combinations with no source turns?

Yes. With categorical grouping fields, a summary can include combinations that have no source rows. In our executed two-turn practice, observed=False produces four speaker-topic pairs, including two zeros. observed=True produces only the two source-backed pairs. A displayed zero records the aggregation result for this supplied table; it does not establish that someone gave a negative answer.

This supplement extends the missing-key exercise above with the opposite display problem. CATEGORY-R57 has no missing keys, no join and no omitted source turn. It tests expansion of the category grid, not speaker identification. All labels and sentences are authored fiction. There is no recording, interview, listening check, recognition test or import into a research application.

### Two turns can produce four displayed pairs

Our separate fixture contains T01 with speaker A, topic door and the invented sentence The side door was open. T02 has speaker B, topic ramp and The ramp was steep. The labels are supplied metadata, not a classification inferred from the words. Both speaker and topic are explicitly constructed as pandas categorical columns, each with two declared levels.

The exact operation groups those two columns and calls size, with sort=True and dropna=False. Setting observed=False returns A/door=1, A/ramp=0, B/door=0 and B/ramp=1. Setting observed=True returns A/door=1 and B/ramp=1. The saved result includes the member IDs for every pair, so the two additional rows can be traced to an empty source set.

Both outputs sum to two source rows. A check limited to that sum would pass while overlooking the change from two displayed pairs to four. Conversely, counting the four summary rows as four contributions would invent a contribution for each empty pair. Record whether a reported number counts source turns, output groups or declared category combinations before interpreting it.

![Two source turns and four categorical pairs](/assets/research-category-grid/grid-pairs-narrow.svg)

### An unused category can expand the display again

A separate copy adds C to the allowed speaker categories without appending any source row. With observed=False, its summary has six pairs. C/door and C/ramp each have zero members. The two original sentences and turn IDs remain unchanged. C is a category declaration in this control, not an additional fictional interviewee with two negative responses.

A second control uses ordinary string columns with the same two turns. In the tested environment, observed=False then returns only two pairs. The declared categorical dtype is material to this mechanism. Changing an option without inspecting field types can therefore leave the reason for an unexpected table unexplained. This exercise does not test file import, all pandas aggregations or another application.

The run used Python 3.13.15 and pandas 3.1.2. Its omitted-observed control matches observed=True. The pandas reference documents that the default changed to True in version 3.0.0. Older examples may describe a different default. Our two comparisons specify the option explicitly; reproduce the actual version and query instead of treating a historical answer as a current default.

![Record the origin of every displayed pair](/assets/research-category-grid/grid-ledger-narrow.svg)

### Keep empty combinations separate from interview answers

For the A/ramp row, the ledger says zero source members in the supplied table. It does not say that A was asked about a ramp, declined to answer, denied a problem or never discussed it elsewhere. The fixture contains no prompt history or complete interview from which those conclusions could follow. Keep the answer state as not inferred.

An intentional full category grid can be useful when a documented analysis requires every permitted combination to appear. The point is to identify its origin, not to universally remove zeros or prescribe observed=True. Retain a field that distinguishes a source-backed pair from a category-grid-only row, and document how any later analytical claim is supported.

This differs from the earlier missing-key control: dropna governs handling of missing group keys, while observed concerns categorical values. All keys here are present. It also differs from the empty-answer-cell practice, which starts with four authored preparation histories behind blank cells. Here the extra rows originate in the summary grid and have no source passage. Neither exercise authorizes a negative-answer inference.

### Reconcile the grid before handing off a summary

Use the manual worksheet to record safe source reference, version, eligible IDs, grouping fields, dtypes and declared category levels. Keep the exact observed and dropna settings, aggregation, software version and saved output. For each displayed pair, list the contributing turn IDs and whether it was source-backed or grid-only. Preserve the source table while investigating differences.

The runnable control passes seventeen named checks: exact pairs and counts, empty membership, both conserved sums, stable source data, the ordinary-string comparison, current default behavior and the unused-category expansion. These checks establish only the declared fixture behavior. They cannot authenticate a source, determine participant identity, assess a theme or certify research quality.

ATLAS.ti already discusses documenting transformations; Harvard Library relates transcription choices to method; Bailey discusses representation decisions. The added contribution here is an inspectable category-grid counterexample and manual worksheet. InstaScript adds no pandas interface, table-summary feature or automated answer detector. Keep private transcripts, recording paths and identity material out of this public exercise.

- [Run the category-grid control](/data/qualitative-category-grid-reproduce.py)
- [Read the executed category-grid output](/data/qualitative-category-grid-example.json)
- [Download category-grid worksheet](/data/qualitative-category-grid-worksheet.txt)
- [pandas groupby options and version change](https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.groupby.html)
- [Empty answer cells and preparation states](/qualitative-empty-answer-cells)

### Category-grid worksheet

```text
CATEGORY-R57 MANUAL CATEGORY-GRID WORKSHEET
Authored fictional practice. No participants, recording or listening.

Safe source reference / version / eligible turn IDs:
Input route / software version / key dtypes:
Declared category levels for each key:
Exact grouping fields / observed / dropna / aggregation:
For EACH output pair: source IDs / count / grid-only or source-backed:
Documented analytical use / answer state / next permitted review:
Saved query and actual output / date:

Practice: two source turns, A/door=T01 and B/ramp=T02.
observed=False: A/door=1, A/ramp=0, B/door=0, B/ramp=1.
observed=True: A/door=1, B/ramp=1.
Both sums=2; only the expanded output has four displayed pairs.
Adding unused speaker category C gives six pairs but two source turns.
The zero pairs have no source members in this supplied table.
Do not infer a negative answer, a missed prompt or an absent theme.
Keep private paths and identity keys in approved project storage.
```
