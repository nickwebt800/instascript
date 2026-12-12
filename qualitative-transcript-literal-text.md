# Can a Transcript Passage Become a Spreadsheet Formula?

Canonical: <https://instascript.app/qualitative-transcript-literal-text>

Yes. A spreadsheet route may interpret formula-like transcript text as an expression. Keep the original wording, use an explicit text-preserving route, and inspect the stored type and a reopened copy before accepting the handoff. A correct turn ID or a familiar cell display does not establish that the passage remains literal text.

[Download literal-text review worksheet](/data/qualitative-transcript-literal-text-worksheet.txt)

This qualitative research transcription guide supplies a fictional review exercise and a plain-text worksheet. It adds no spreadsheet importer or formula sanitizer to InstaScript. No participant data, spreadsheet application, formula execution or listening review was used in the practice.

## A different check from keeping the right row

An excerpt table can preserve its turn reference and field boundaries while changing how a passage is interpreted. If an interview discusses a mathematical expression or software instruction, its transcript may legitimately contain an equals sign. The transfer requirement is to retain those characters as source text, rather than asking the receiving program to calculate them.

[Microsoft documents that an Excel formula starts with an equals sign](https://support.microsoft.com/en-us/excel/calculation-operators-and-precedence-in-excel). [OWASP describes formula interpretation in spreadsheet-compatible exports](https://community.owasp.org/attacks/CSV_Injection), including differences between applications and save/reopen behavior. These sources establish the general risk. They do not establish how your selected application, version and import settings handled a particular research file.

[ATLAS.ti's documentation guide](https://atlasti.com/research-hub/data-documentation-qualitative-research) already recommends recording preparation and transformations. [Harvard's recording and transcription guide](https://guides.library.harvard.edu/c.php?g=796889&p=10476360) connects transcription choices to the research method. Our narrower contribution is an explicit acceptance worksheet that separates source characters, destination type and saved-copy evidence.

## Our fictional source: an expression is the passage

LITERAL-R46 contains one invented source record. Its turn reference is T01, its version is V1 and its complete text is =1+1. The fixture author declares that these four characters are the passage to preserve. They are not a quotation from a participant, an automatic transcript or a claim that people commonly say this exact expression in interviews.

The exercise asks a reviewer to decide whether a fictional handoff meets a deliberately strict contract: the same turn and version, the exact source characters, an established text type, and a checked saved copy. It does not ask whether the mathematics is correct. Replacing the expression with its arithmetic result would answer a different question and would change the passage.

![Keep source text separate from a formula result](/assets/research-literal-text/01-wide.svg)

Our first authored observation records T01, V1, a text type, the unchanged expression and a completed reopen check. The policy accepts this fixture handoff. This is an acceptance of the supplied fictional observations, not independent evidence that an application produced them. In a real handoff, the reviewer must obtain those observations from the actual route.

Our second authored observation has exactly the same stored-character field but declares its destination type as formula. The policy holds it. Comparing character strings alone would miss the difference because both observation records contain =1+1. The type check asks whether those characters remain literal passage data or have been assigned an executable role.

The third authored observation supplies the number type and the string 2 as the retained value. Its turn and version still match. The policy nevertheless holds it for both type and wording. A stable source locator does not make a changed value an acceptable quotation. There is no formula engine in this exercise: the number is a deliberately supplied counterexample, not a measured calculation result.

## Our controls: matching appearance and added prefixes

A fourth observation leaves the stored type unknown while keeping the original characters. The policy holds it rather than inferring a text type from appearance. A screenshot can support what was visible, but a display alone may not establish whether the underlying cell is a constant or a formula. Record the application control or saved-artifact evidence actually inspected; leave unavailable evidence pending.

Another observation supplies an apostrophe as an additional literal first character. Under this fixture's exact-character contract, that is a wording mismatch. This does not claim that typing an apostrophe into a particular application necessarily stores it as part of the value. Applications can treat entry markers differently. The counterexample asks what to do if the saved destination really contains an added character.

Do not turn that distinction into a universal instruction to strip apostrophes, tabs or equals signs. A source passage may legitimately contain those characters. OWASP notes both mitigation tradeoffs and the absence of a universal CSV sanitization strategy for every consumer. Choose and test a route appropriate to the actual destination, while retaining an untouched source and documenting any transformed viewing copy.

The first-view-only observation has the right references, type and characters but no completed reopen check. Our policy holds it because this exercise explicitly includes persistence in the handoff requirement. The result says that one condition remains unobserved. It does not establish that the file is corrupt or that reopening would fail.

Separate controls change the turn reference, change the version and omit the stored text. Each is held. These controls prevent a literal-text check from approving the wrong source or an incomplete record. The checker reads only its embedded fictional observations. It cannot discover files, inspect a workbook or verify that a reviewer performed the steps described by a record.

## Our worksheet: collect evidence from the receiving route

![Check characters, type and the saved receiving copy](/assets/research-literal-text/02-wide.svg)

Download the [plain-text review worksheet](/data/qualitative-transcript-literal-text-worksheet.txt). In approved project storage, record source version and turn, exact expected characters, application/version, entry or import route, declared text setting, observed stored type, observed complete value, saved artifact, reopen result and unresolved decision. The worksheet contains labels only and sends nothing to a server.

Begin with permitted practice material. Establish the text-preserving setting before transfer where the application provides one. Inspect the actual imported value and type. If the workflow includes saving, exporting or reopening, inspect that receiving artifact too. A successful preview should not silently stand in for an untested later step. We did not execute these destination trials for this article.

If interpretation changes, stop using the affected destination values as literal quotations. Return to the retained source, investigate the exact route and keep any changed viewing copy separately identified. Do not try to reconstruct missing wording from a calculated result. Several different source expressions can produce the same result, so arithmetic agreement cannot recover an original passage.

## Reproduce the authored policy checks

Download the [Python runner](/data/qualitative-transcript-literal-text-reproduce.py) and [saved observations and results](/data/qualitative-transcript-literal-text-example.json). A standard Python 3 installation is sufficient. The runner accepts no study-file path, performs no network request, writes no spreadsheet and evaluates no formula. It prints its fictional records, decisions and named assertions as JSON.

The checks cover the accepted literal observation, eight held observations, unchanged input records, missing reopen evidence, unknown observations and a JSON string roundtrip. Passing them establishes properties of this authored review policy. It does not establish successful Excel, Google Sheets or qualitative-analysis-software import, complete protection against formula injection, speech accuracy or research disclosure permission.

## Related checks and InstaScript boundaries

The [reference-import guide](/qualitative-transcript-id-import) checks identifier conversion and ambiguous joins. The [CSV-record guide](/qualitative-transcript-csv-records) checks complete field boundaries. This exercise adds the separate question of whether a passage has been assigned a formula role. A handoff may need all three checks.

[Audio to Text](/audio-to-text) creates editable English drafts from browser-decodable local media up to 100 MB. Initial use downloads model resources; cached resources may still require initialization. This manual guide adds no CSV or workbook input, automatic research validation or cloud transcript history. Local files and edits stay in the browser. Instagram URL retrieval involves servers and possible fallbacks. YouTube tools read existing captions; successful queries may be cached for one hour. See the [privacy policy](/privacy).
