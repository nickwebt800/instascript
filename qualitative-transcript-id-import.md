# Can Spreadsheet Import Change Research Transcript IDs?

Canonical: <https://instascript.app/qualitative-transcript-id-import>

Yes. A transcript reference such as 007 can lose its leading zeros when an importer treats it as a number. Keep reference columns as text, retain the original export, and compare the saved destination values with the original references before joining quotations to transcripts. A file opening successfully does not establish that its identifiers survived.

[Download the reference-import worksheet (CSV)](/data/qualitative-transcript-id-import-worksheet.csv)

## What is the practical problem?

Qualitative research transcription often produces more than dialogue. A team may keep an excerpt table with a transcript reference, version, passage reference and selected wording. A reference that looks numerical can still be a label. Calculating with it is unnecessary, and changing its characters can break the link between the table and the intended source.

[ATLAS.ti's documentation guide](https://atlasti.com/research-hub/data-documentation-qualitative-research) describes using participant codes and recording the history of transcripts and transformed datasets. [Its formatting guide](https://atlasti.com/guides/interview-analysis-guide/transcription-formatting) discusses speaker labels, line references and metadata. Those are useful organizational principles. The narrower question here is whether a destination preserves the exact reference strings used by your project.

[Microsoft's guidance](https://support.microsoft.com/en-us/excel/keeping-leading-zeros-and-large-numbers) describes automatic conversions and text-column import options. Available controls depend on the Excel version and route. Our practice below uses Python's standard CSV library and an explicitly authored conversion rule. We did not import these files into Excel, Google Sheets or qualitative analysis software, and the results are not observations of those applications.

## Our fictional exercise: four references become two keys

![Separate identifier text from an arithmetic value](/assets/research-id-import/01-wide.svg)

ID-R30 is entirely invented. There are no participants, recordings, real source locations or reviewed quotations. The embedded table contains four different transcript references: 007, 7, 000 and 0. Each has version V1, passage P1 and its own invented wording. The declared rule is that these four strings identify four distinct fixture records. This is a teaching convention, not a recommendation to use confusing codes in a real project.

The first record, 007, says “The paper gate stayed shut.” The second, 7, says “The wooden gate opened.” The third, 000, says “The blue shelf was empty.” The fourth, 0, says “The green shelf was full.” These sentences were written for this practice. Their differences help reveal an incorrect source association; they are not transcribed speech or claims about recognition quality.

The runner reads its embedded CSV through csv.DictReader. In this ordinary configuration the four reference fields remain strings. It writes and reads a fresh CSV and compares the complete field values. This component roundtrip preserves all four identifiers and their distinct wording. It does not establish a successful download, a destination application's import or a recording association.

Next, our authored numeric policy accepts only nonempty ASCII digit strings and replaces each with the decimal string of its integer value. It maps 007 to 7 and 000 to 0. The four distinct identifiers have become two keys. That loss is introduced by our explicit conversion step. It is not an unavoidable property of CSV, a measured failure rate or a simulation claimed to match any particular spreadsheet's inference rules.

An exact lookup for original reference 007 now finds nothing in the converted keys. A numeric lookup for 7 finds two candidates, with conflicting invented wording. Selecting the first candidate would hide this ambiguity. Our lookup instead reports ambiguous. A legitimate association needs the original reference and the appropriate project scope, not whichever row happens to appear first.

## Our controls: quoting and padding answer different questions

We also serialize every field with CSV quotation marks. Reading those bytes with the same library still returns the original strings. Applying the separate numeric policy afterward still merges the same pairs. Quotation marks delimit a field in this exercise; they do not prevent a later conversion that our own code explicitly requests. This demonstrates a separation of steps, not a universal guarantee about application import behavior.

Our second control tries to repair the converted identifiers by padding every key to three characters. Both 007 and 7 then become 007; both 000 and 0 become 000. The result looks consistently padded but cannot recover the original variable-width references. If a project instead declares that all references have a fixed width, that is a different source contract. Establish it from the authoritative project record before applying a repair. Visual uniformity alone cannot supply missing information.

The refusal controls matter too. The numeric policy rejects an empty string, a space-padded value, a signed number and an alphanumeric label. It does not silently turn a missing reference into zero or trim a value and declare it unchanged. These refusals belong to our authored policy. Real applications can behave differently, so test the actual route rather than borrowing these outcomes as product evidence.

Our lookup additionally requires version and passage fields. A control table adds another version of 007; a versionless lookup is then ambiguous even though the reference's characters remain intact. This separates two problems: preserving a string and selecting the right record within its scope. The [speaker-label scope practice](/qualitative-speaker-label-scope) explores scope collisions; the new experiment adds an explicit conversion that destroys formerly distinct keys.

## Our worksheet: inspect the destination before using a join

![Compare original values with the saved destination](/assets/research-id-import/02-wide.svg)

Download the [blank worksheet](/data/qualitative-transcript-id-import-worksheet.csv) and use it only in your approved project storage. Record the source version, exact reference field, intended text type, application and version, import route, observed stored value, inspected saved artifact and decision. Keep a copy of the original export. A screenshot of a padded display may not reveal the stored value used by a later export or join.

For a real destination test, declare the condition before importing: preserve each reference character, retain the required version and passage fields, and keep distinct source keys distinct. Inspect the stored values and a fresh export or equivalent saved artifact where the route permits it. Close and reopen the destination if persistence is part of the requirement. Record what you actually observed at each step; leave an inaccessible or untested step pending.

If two references collapse, stop using that converted field as an unambiguous join key. Return to the retained original and investigate the import settings. Do not infer an original length from the appearance of a repaired column, and do not fix every row by copying the first matching source. Record which artifact changed and which downstream associations still need review. This exercise does not scan a filesystem, repair a research project or discover every affected copy.

## How can I reproduce the practice?

Download the [Python runner](/data/qualitative-transcript-id-import-reproduce.py), [fictional input CSV](/data/qualitative-transcript-id-import-fixture.csv) and [saved output](/data/qualitative-transcript-id-import-example.json). Run the Python file with a standard Python 3 installation. It uses embedded strings and standard-library modules, accepts no study-file path and makes no network request. Compare its observations and check names with the saved JSON. The public CSV duplicates the embedded teaching input for inspection; the runner does not silently read a nearby file.

The checks cover literal roundtrip preservation, two conversion collisions, exact and ambiguous lookup, quoting, failed padding recovery, invalid-input refusals and version scope. Passing them establishes only these constructed properties. It does not establish accuracy, anonymity, disclosure permission or successful import into an external application. The [workflow-selection guide](/qualitative-transcription-software-test) explains why component evidence and an observed destination result need separate decisions.

## Does InstaScript import research reference tables?

No. This is a manual guide and a public fictional practice, not a new spreadsheet importer or project database. InstaScript's local-media speech workflow produces editable English drafts from browser-decodable files up to 100 MB. Initial use downloads model resources; cached resources can still require initialization. It does not assign persistent participant identities, validate research joins or manage project versions. Local files and edits remain in the browser. Instagram URL fetching involves servers; YouTube tools read existing captions and successful queries may be cached for one hour. See the [privacy policy](/privacy).

## Check field boundaries before identifier types

Before checking reference types, confirm that each complete answer remains in its intended field. The [multiline CSV exercise](/qualitative-transcript-csv-records) shows why three invented turns can occupy five physical lines including the header, and why row count alone can miss changed wording. It adds no spreadsheet importer.

![Preserve complete answer fields](/assets/research-csv-records/02-narrow.svg)

Fictional CELL-R41; no recording or application import.

## Check the passage type as well as its reference

An intact reference does not establish that the associated passage remains literal text. The [literal-text handoff practice](/qualitative-transcript-literal-text) separates source characters, destination type and saved-copy evidence using fictional observations. It adds no spreadsheet importer or formula sanitizer.

![Check the stored passage as well as its reference](/assets/research-literal-text/02-narrow.svg)

Fictional LITERAL-R46; no application import or formula execution.
