# Can One Interview Answer Span Multiple CSV Lines?

Canonical: <https://instascript.app/qualitative-transcript-csv-records>

Yes. A quoted CSV field can contain a line break, so one interview answer may occupy several physical lines while remaining one record. Use a CSV-aware reader and compare the parsed fields with the retained source before coding. Counting lines or splitting on every comma can break an answer and detach its speaker reference.

[Download CSV handoff worksheet](/data/qualitative-transcript-csv-records-worksheet.csv)

This qualitative research transcription companion provides an original fictional CSV exercise and a manual handoff worksheet. It does not add a CSV importer to InstaScript. No participant recording, speech recognition, listening check or spreadsheet application was used in the exercise.

## Why readable text can still be a broken table

A research team may move selected interview turns into a table for review. The export looks readable in a text editor, but the recipient needs to recover each complete answer alongside its intended turn and speaker fields. A comma within an answer is dialogue content. A comma between fields is structure. A reader needs the file's quoting rules to distinguish them.

[ATLAS.ti's documentation guide](https://atlasti.com/research-hub/data-documentation-qualitative-research) discusses recording preparation and transformations. [Harvard's recording guide](https://guides.library.harvard.edu/c.php?g=796889&p=10476360) connects transcription decisions with the research method. Those broader principles already support documenting a handoff. Our narrower contribution is a reproducible field-boundary counterexample, with the original strings and expected output available below.

## Our fictional input: three turns, five physical lines

CELL-R41 contains three invented turns and four columns: turn, speaker, text and note. T01 belongs to fictional speaker P-A. Its text begins with I said, includes the quoted phrase wait, please., and continues with Then I left. after an embedded CRLF line break. The quotation marks and comma belong to this authored answer. No recording supports it, and the line break does not establish a pause or a second speaker.

T02 belongs to P-B and says The gate stayed shut. T03 returns to P-A and contains two leading spaces, No, I did not., and two trailing spaces. Its note field is empty. These deliberate differences give the comparison something specific to check: complete wording, whitespace, embedded quotation marks and an empty final value must remain in the intended fields.

![A physical line break can remain inside one answer](/assets/research-csv-records/01-wide.svg)

The runner writes a header and these three records using Python's CSV writer, CRLF record separators and ordinary minimal quoting. The resulting file has five physical lines when counted with splitlines: one header, two physical lines occupied by T01, and one each for T02 and T03. The CSV reader returns three data records. Four physical lines after the header are therefore not four interview turns in this fixture.

The downloadable fixture contains exactly those serialized bytes. Open it as text to inspect the doubled quotation marks and embedded line break; use a CSV-aware reader to inspect the four logical fields. Neither view is a listening review. The speaker labels are invented fixture references, not authenticated participant identities.

## Our failure control: split every line and comma

The first counterexample deliberately calls splitlines and then splits each physical line at every comma. It treats the comma inside wait, please. as a column boundary. It also treats the continuation Then I left. as a separate row even though that text remains inside the quoted answer. Some resulting rows have the wrong number of fields, and the reconstructed table differs from the original.

This is an explicit mistake in our comparison code. It is not an observed defect in Excel, Google Sheets, a transcription service or qualitative analysis software. The proper CSV reader preserves all three records and their field values in the same Python process. A successful component roundtrip does not establish what an untested destination will do with those bytes.

The [CSV format document, RFC 4180](https://www.rfc-editor.org/info/rfc4180/), describes quoting fields that contain commas, quotation marks or line breaks, and doubling quotation marks within a quoted field. It is an Informational RFC, not a guarantee that every application uses the same dialect. Agree on delimiter, quoting, encoding, header and newline handling for the actual route.

## Our second control: the record count can pass while text changes

We replace T01's internal CRLF with one space and write another valid CSV. Reading it still produces three data records with four fields each. Yet the text differs from the original. A record-count check alone misses that alteration. Whether a project permits flattening line breaks is a declared transformation decision; the exercise's exact-preservation requirement does not permit it silently.

A separate control trims the spaces from T03. The sentence looks similar on screen, but literal equality fails. We also serialize every field with quotation marks. Those file bytes differ from the minimally quoted version while both parse to the same values. File identity, field-value identity and visible appearance therefore answer different questions. Decide which condition a handoff needs before interpreting a difference.

![Validate both record structure and complete field values](/assets/research-csv-records/02-wide.svg)

Our small table checker rejects a row with too few fields and a reordered header. That helps expose obvious structural mismatch, but it does not validate every possible CSV dialect or establish that wording is faithful to speech. Two wrong files can share a record count and column shape. Preserve the trusted source values for the comparison rather than promoting a tidy table to an authoritative transcript.

## Our worksheet: test the actual destination route

Use the [handoff worksheet](/data/qualitative-transcript-csv-records-worksheet.csv) in approved project storage. Record source version, turn reference, declared encoding and dialect, application/version, import route, expected record count, observed count, exact-field comparison, saved-artifact check and decision. Keep a failed or untested step visible instead of marking the entire transfer complete because a file opened.

For a destination trial, begin with permitted practice data containing a comma, a quotation mark, a line break, an empty final field and any whitespace your project must preserve. Inspect the imported complete values and their associated references. If persistence matters, save, reopen and inspect an export or equivalent stored artifact where the application allows it. Record the actual result; the Python fixture cannot certify that application route.

Do not repair a broken row by copying the speaker from whichever line happens to precede it. Return to the retained export and read its structure correctly. If the destination intentionally transforms text, keep that rule and the changed artifact distinguishable from the source. The [reference-import guide](/qualitative-transcript-id-import) addresses a separate check: keeping identifier characters intact after a table has been parsed.

## Reproduce the twenty checks

Download the [Python runner](/data/qualitative-transcript-csv-records-reproduce.py), [fictional CSV](/data/qualitative-transcript-csv-records-fixture.csv) and [saved JSON output](/data/qualitative-transcript-csv-records-example.json). Run the Python file with Python 3. It uses embedded strings and standard-library modules, accepts no study-file path and makes no network request. Twenty assertions cover parsing, exact values, the naive split, alternate quoting, flattening, trimming and structural refusals.

[Python's CSV documentation](https://docs.python.org/3/library/csv.html) explains its reader, writer and newline handling. The exercise uses an in-memory stream with newline translation disabled. It is a small component demonstration, not a full application interoperability test, speech-accuracy benchmark or review of a research dataset. The saved output lists every assertion so the scope can be checked directly.

## InstaScript boundaries

[Audio to Text](/audio-to-text) creates editable English drafts from browser-decodable local media up to 100 MB. Actual decoding determines support for MP3, WAV, M4A, OGG, MP4, MOV and WebM. First use loads language-check and English-recognition resources; cached model resources can still require initialization. This article provides manual practice downloads and no CSV import, spreadsheet export or project-history service.

Local files and subtitle edits stay in the browser. Public Instagram URL fetching involves servers and possible fallback services. YouTube tools read existing captions, and successful queries may be cached for one hour. See the [privacy policy](/privacy). Keep private interview material within the storage and access arrangements approved for your project.

## Check characters before parsing fields

A CSV reader checks field structure after bytes have become text. A successful decode can still produce different characters. The [encoding exercise](/qualitative-transcript-encoding) demonstrates a strict-codec misreading and replacement collisions with authored text; it adds no automatic repair service.

![Retain bytes and compare characters](/assets/research-encoding/02-narrow.svg)

Fictional BYTE-R43; no interview or application trial.
