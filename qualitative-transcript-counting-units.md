# Do Transcript Bullets Count as More Research Evidence?

No. Splitting one answer into three bullets creates three display rows. It does not create three interviewees or three independent interviews. Keep the source person and turn attached to each bullet, and name the unit counted before reporting a number. A count of formatted excerpts answers a different question from a count of participants.

This qualitative research transcription exercise uses invented text only. There is no recording, participant, human listening test or recognition run. It demonstrates a narrow bookkeeping problem, not a recommended counting method for every qualitative study. Choose your analytic approach before deciding whether any frequency table belongs in the report.

## Try two layouts of the same words

In fictional STEPS-R17, person F01 supplies turn T01: “The stairs were steep. The signs were small.” Person F02 supplies T02: “The signs were small.” These sentences were authored for this exercise. They are not quotations from a study or a source webpage.

Layout A has two rows: one row for the complete T01 and another for T02. Layout B divides T01 at the sentence boundary and leaves T02 intact. It has three rows. Nothing was added to the interview corpus. There are still two fictional people and two turns. Joining the two T01 fragments with one space reconstructs its original text exactly.

Now copy the stairs bullet into a second worksheet tab and combine the tabs. There are four rows, while the number of source people remains two. The copied row is useful as a deliberate trap: a tally of displayed rows can grow through a clerical operation. Repeated display is not additional testimony. This is an arithmetic observation in the saved fixture, not evidence about how often researchers make this mistake.

A second trap is subtler. The two signs sentences have identical wording, but they come from different fictional people. Removing duplicates solely by text would erase one source. Keeping every row without its provenance would count a copied stairs row twice. A defensible duplicate rule needs an explicitly chosen identity; identical wording alone cannot decide it.

![Splitting display rows leaves two fictional source people unchanged](/assets/e17-layout-v1.svg)

## Record the counting question before changing layout

Write the intended claim in ordinary language. For example: “How many distinct fictional people mention signs in these two supplied turns?” Its denominator is the two supplied people, not the number of bullets. Both people have a signs sentence. That statement applies only to the authored fixture. It supplies no population estimate, prevalence claim or real finding.

A different question, “How many displayed rows contain the word signs?”, gives two rows in both layouts here. That accidental agreement does not make row counts equivalent to people counts. Replace a response with two signs sentences and the relationship can change. Inspect the unit definition rather than relying on one matching total.

Use separate fields for person, source turn, transcript version, displayed fragment, fragment identity, analysis label and counting unit. Keep a copied-display marker when a fragment appears more than once. Store a decision about which appearances contribute to which table. This worksheet is manual documentation; it does not validate a research design or decide whether a passage supports a theme.

![Copied displays and identical wording require separate identity checks](/assets/e17-identity-v1.svg)

## What the runnable example actually checks

The accompanying Node script creates both layouts from the same two authored turns. Twelve assertions check row totals, stable person and turn totals, exact reconstruction, the deliberate duplicate case, the loss caused by text-only deduplication, and the distinct identities behind equal wording. The saved JSON shows the complete strings and counts. A passing result says that these tiny data structures follow the declared rules. [Download the Node exercise](/data/qualitative-transcript-counting-units-reproduce.cjs) and [saved output](/data/qualitative-transcript-counting-units-example.json).

It cannot establish semantic equivalence, determine whether punctuation changes meaning, select a coding unit or show that a qualitative software package handles identifiers correctly. The exercise uses person, turn and text together only for these supplied strings; repeated identical wording within the same turn would need stable occurrence identifiers. No external analysis application was imported into, and no speed or accuracy measurement was performed. Before using another program, declare and test its actual import behavior separately.

## Keep formatting choices separate from reporting choices

[ATLAS.ti's clean-transcription guide](https://atlasti.com/guides/interview-analysis-guide/clean-transcription-research) discusses paragraphing, speaker labels, project conventions and checking against recordings. Its [formatting guide](https://atlasti.com/guides/interview-analysis-guide/transcription-formatting) covers speaker turns and source references. These are existing topics, not discoveries of this article. [Harvard Library](https://guides.library.harvard.edu/c.php?g=796889&p=10476360) relates transcription choices to the study's methodology. Our narrower contribution is the authored two-layout and copied-row counterexample, which keeps row totals and source totals separate without prescribing a coding unit.

## Use the draft within its limits

InstaScript can prepare editable English drafts from browser-decodable local media up to 100 MB. It does not identify research participants, count themes or approve analytic claims. Model resources download on first use; cached resources may still need initialization. Local files and edits remain in the browser. Instagram lookup uses servers; YouTube tools retrieve existing captions, and successful queries may be cached for one hour.

## Does this recommend counting themes?

No. [Nicmanis (2024), in the section on counting analytic strata](https://journals.sagepub.com/doi/10.1177/16094069241236603), discusses quantification within reflexive content analysis and makes its use conditional on the methodological and epistemological approach. That section also cautions that a more frequent account is not necessarily more important. Those are method-specific limits, not a universal endorsement of counting across qualitative approaches. Our arithmetic exercise does not establish that your project should quantify themes.

If your approach does not call for counts, keep the source identifiers for traceability and omit the tally. If a report uses a count, state what it counts and preserve enough provenance to reproduce that count. The fictional strings here establish no research findings.

[Download the practice worksheet](/data/qualitative-transcript-counting-units-worksheet.md). Read the [existing guide to selecting evidence and context](https://instascript.app/qualitative-coding-evidence) for the separate question of what text supports a code.


## Can merging transcript tables multiply the same quotation?

Yes. When a coding row matches several source rows, a table join can repeat the passage without adding another interview occurrence. Inspect the matching keys and expected matches before interpreting the joined row total. A complete source key can remove unintended version matches, while several legitimate coding labels may still refer to one source passage.

This supplement extends the copied-row example above. JOIN-R50 is a new authored fictional exercise, executed with Python and its standard-library SQLite engine. It contains no recording, research participant, listening review or external qualitative-software import. The numbers describe the supplied tables only. It is not a new transcription feature or a recommendation that every qualitative method should report counts.

## Our two-version, two-code counterexample

The source table has two rows: case F01, passage T01, versions V1 and V2. Both deliberately contain the invented sentence The signs were small. The coding table has records C1 and C2, both pointing to F01/V2/T01, with the authored labels navigation and accessibility. The labels are teaching inputs, not findings inferred from the sentence. The source versions have equal wording so that looking only at the words will not reveal a wrong version match.

Our incomplete query joins on case and passage but omits version. Each coding row matches both source versions. The saved output has four rows: C1 with V1, C1 with V2, C2 with V1 and C2 with V2. Two rows pair a V2 coding reference with a V1 source. No new interview, person, passage occurrence or coding decision was added. The multiplication comes entirely from the declared join condition.

Our corrected query includes version. It returns two rows, one for C1 and one for C2, both with source V2. These are two coding attachments to the same versioned passage. They are not automatically two independent pieces of testimony. Nor are they necessarily an accidental duplicate: two distinct labels can be intentionally attached to one passage. Name the output unit before deciding whether its row count is useful.

Selecting only distinct wording from that two-row result returns one string and discards the distinction between C1 and C2. Keeping both rows and calling them two source passages would make the opposite mistake. Retain coding identity separately from source identity. A deduplication rule based only on the sentence cannot answer both questions.

![Two codes match two source versions before the version condition is added](/assets/research-join/01-multiplication.svg)

Authored fictional JOIN-R50; no study or application import.

## Run the controls before adapting the worksheet

Run the downloaded Python file with Python 3; it uses an in-memory database, embedded fictional rows and no network or study-file input. Compare the two saved queries and every output row with the supplied JSON. Fourteen checks cover input totals, multiplication, version mismatches, retained code identities, source identity, text-only collapse and refusal cases. The saved output records the Python and SQLite versions used.

The lookup control requires a nonempty case, version and passage reference and exactly one source row. It refuses a missing version and an unknown version. Finally, the exercise deliberately inserts a duplicate full source key; lookup then refuses that ambiguity too. Adding more columns to a join does not guarantee uniqueness if those columns still identify multiple rows. In a real workflow, define the key and check its actual uniqueness rather than copying this field list unexamined.

The fixture has no unmatched coding rows initially. Its unknown-version refusal is a separate lookup control, not a measured count of unmatched study records. For a real export, keep an explicit unmatched-record report: a join that silently drops unmatched codes can shrink a table just as incomplete matching can expand it. A desired final row total alone does not prove the right records survived.

Use the blank join-review worksheet to record the intended output unit, input versions, complete source key, coding key, expected matches per coding row, duplicates, unmatched records and before/after totals. Retain the query or exact transformation instructions with the saved output. Keep the source table unchanged while investigating. Restricted identity keys and private file paths belong only in approved project storage.

![Check output unit, complete keys, exceptions and valid coding labels](/assets/research-join/02-checks.svg)

Authored fictional JOIN-R50; no study or application import.

## What these results establish

The checks establish the declared behavior of this small SQLite example. They do not authenticate source references, assess a code, validate a research method, certify privacy or show how Excel, Google Sheets or any qualitative-analysis application imports a table. Test the actual destination separately when it matters. InstaScript does not merge research tables or manage project identifiers.

ATLAS.ti already explains documenting source preparation and transformations, and Harvard Library relates transcription choices to the study method. SQLite documents how joins combine matching rows. Our additional material is the executed two-version counterexample, explicit refusal controls and manual worksheet. It supplies no competitor-wide absence claim, market statistic or promise of search indexing.

- [Download the Python join exercise](/data/qualitative-transcript-join-reproduce.py)
- [Inspect the executed JSON](/data/qualitative-transcript-join-example.json)
- [Download the join-review worksheet](/data/qualitative-transcript-join-worksheet.txt)
- [SQLite join documentation](https://www.sqlite.org/lang_select.html#determination_of_input_data_from_clause_processing)
- [ATLAS.ti data documentation](https://atlasti.com/research-hub/data-documentation-qualitative-research)
- [Harvard recording and transcription](https://guides.library.harvard.edu/c.php?g=796889&p=10476360)
