# Can Unicode Normalization Move a Coded Transcript Quote?

Canonical: <https://instascript.app/qualitative-transcript-normalization>

Yes. Canonically equivalent text can use different numbers of Unicode code points. An unchanged-looking passage can therefore have a new character position after normalization. Retain the source version, name the counting unit and inspect the selected quotation in the receiving copy before transferring its code.

[Download quotation-position worksheet](/data/qualitative-transcript-normalization-worksheet.txt)

This qualitative research transcription companion supplies an original fictional string experiment and a manual worksheet. It adds no normalization service, quotation migrator or automatic research coding to InstaScript. No participant recording, listening verification or qualitative-analysis application was used.

## The handoff question: which text does this position address?

A character position belongs to a particular string and counting rule. A review record that says only start 18 leaves out both. A destination might count Unicode code points, UTF-16 code units or another unit. Even when both sides count code points, a text transformation can change the positions. A readable imported transcript and an attached code label do not establish that the old position still selects the intended quotation.

The [Unicode normalization specification](https://www.unicode.org/reports/tr15/) distinguishes canonical equivalence and explicitly discusses equivalent offsets. This is different from an encoding mistake: both strings below are valid Unicode, and both survive their own strict UTF-8 roundtrip. The question is whether an annotation still addresses the intended span after a documented transformation.

## Our fictional source: a combining accent before the quote

NORM-R47 begins with the authored line P-A: Café opens. The door stays shut. In the retained source, the accented letter is deliberately written as U+0065, LATIN SMALL LETTER E, followed by U+0301, COMBINING ACUTE ACCENT. The runner spells that sequence explicitly, so its input does not depend on how a text editor happens to save an accented letter. P-A is an invented label; there is no speaker or recording behind this sentence.

We create a separate copy with Python's NFC normalization. In that copy the two-code-point sequence becomes U+00E9, LATIN SMALL LETTER E WITH ACUTE. The strings are canonically equivalent, but they are not identical code-point sequences. Correct rendering should represent the same accented letter; this experiment does not measure the behavior of a font or assert that every application displays the strings identically.

Our selected quotation is The door stays shut. It contains only ASCII characters and has no accent itself. In the original, its zero-based code-point span is 18 to 38, with 38 excluded. In the normalized copy its span is 17 to 37. The transformation before the quote has shortened the prefix by one code point. The selected words did not change, yet the locator did.

![A combining accent changes the prefix length](/assets/research-normalization/01-wide.svg)

## Our stale-location control: the code survives but the selection does not

Reusing 18 to 38 on the normalized copy selects he door stays shut. The initial T is missing. Python slicing also accepts an end beyond the end of this particular string, so the operation finishes without an exception. A successful operation is therefore a poor acceptance test: inspect the selected characters. Another environment could reject an out-of-range end instead; we observed Python string slicing, not a universal annotation-import behavior.

The runner then locates the exact quotation in the normalized copy. Selecting 17 to 37 returns the complete expected quotation. That establishes a new exact match in this fixture. It does not authorize the old analytical code, verify that the line represents speech, or demonstrate an automatic mapping for arbitrary text. Retain the old span and record the new candidate separately so a reviewer can see the transformation.

Our second control appends the same quotation to the invented source before normalization. The resulting copy contains two exact matches. Finding identical words now cannot determine which occurrence an annotation intended. The saved output lists both positions. Do not silently choose the first: use the retained source context and an approved mapping process, then leave the decision pending if the evidence is insufficient.

## Our controls: equivalence, preservation and limits

Applying NFC again to the normalized copy leaves it unchanged. That idempotence check describes the operation; it does not mean old offsets can be reused. A stable destination string still differs from the original string on which those offsets were measured. Likewise, both strings encode and decode strictly as UTF-8 without error. Encoding success cannot resolve a position mismatch caused after decoding.

The UTF-8 hashes of the two strings differ. Here that is expected because the actual sequences differ; it is not evidence that somebody changed the intended words or that either string is corrupt. Hashes support exact-artifact identification. Canonical equivalence answers a different question. Keep both observations rather than changing the source until a convenient hash matches.

For this deliberately decomposed fixture, NFD of the NFC copy reproduces the source sequence. That is a narrow control, not a general promise to recover every original sequence from normalized text. A normalization process can map different starting representations into one result. Retain the original instead of relying on a later reversal as your only source record.

The ASCII-only control remains unchanged by NFC. Two additional checks show that NFC does not remove the difference between cafe and café, and does not fold straight and curved apostrophes into one form. Do not turn normalization into an undocumented accent-removal or punctuation-replacement rule. Those are different transformations that may matter to a project's transcription convention.

![Keep source, transformation and destination selection together](/assets/research-normalization/02-wide.svg)

## Our worksheet: separate the locator from the coding decision

Record the retained source and destination versions, transformation and normalization form, runtime and Unicode database version, coordinate unit, exact expected quotation, original span, destination candidates, inspected selection, surrounding context and unresolved review decision. Download the [manual worksheet](/data/qualitative-transcript-normalization-worksheet.txt). Its labels contain no study material and submit nothing to a server.

Use permitted practice text before testing an actual destination route. Inspect the complete selection after import and, where relevant, after saving and reopening. This article did not execute those application trials. Leave those fields pending rather than treating a component result as evidence that a named research package preserves annotations. A successful locator check also remains separate from deciding whether a code is appropriate.

## Reproduce the sixteen checks

Download the [Python runner](/data/qualitative-transcript-normalization-reproduce.py) and [saved output](/data/qualitative-transcript-normalization-example.json). Run the script with Python 3. It accepts no study-file path, performs no network request and prints its inputs, code-point sequences, positions, runtime versions and sixteen named assertions. Its only inputs are the authored fictional strings.

[Python's unicodedata reference](https://docs.python.org/3/library/unicodedata.html) documents the normalization operation. The public runner records the database actually used; the latest documentation's version need not equal the local interpreter's version. These are component checks, not a speech-accuracy test, application certification or performance benchmark.

## Control: unchanged text, different counting rules

A locator can disagree without any normalization. UNIT-R48 uses one authored fictional line with the prefix P-A:, a space, U+1F642 and another space before The door stays shut. In the runnable source U+1F642 is one supplementary Unicode character. There is no participant or recording. NFC leaves this supplied string unchanged.

The quotation starts at zero-based code-point position 7, but at position 8 when the same prefix is counted as UTF-16 code units. Its end-exclusive spans are 7 to 27 and 8 to 28 respectively. Both correctly interpreted spans select the same words from the same source. The extra unit is before the ASCII quotation.

Using the UTF-16 numbers as Python code-point indices instead selects he door stays shut. The initial T is missing. This resembles the stale-span failure above, but the source text has not changed. A source version and normalization form alone cannot resolve an unstated counting rule.

The separate runner executes eight checks: both correct selections, the two declared starts, a wrong-unit counterexample, an unchanged NFC control, an ASCII-length control and source preservation. These are Python string operations on authored fiction. They do not establish the locator contract of a research application, font rendering or annotation import behavior.

In your manual handoff record, add the exporting unit, receiving unit, zero-based or one-based convention, end-inclusive or end-exclusive convention, expected quotation and inspected selection. Leave unknown units unresolved. Do not subtract one everywhere: another prefix may contain a different number of supplementary characters. Test a permitted practice copy through the actual destination, including save and reopen, before relying on its locator contract.

[Download the eight-check control](/data/qualitative-transcript-unit-control.py) and [executed output](/data/qualitative-transcript-unit-control.json). [MDN documents JavaScript string length in UTF-16 code units](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/String/length); this Python exercise is not a JavaScript application trial.

![Unchanged source: code-point span 7 to 27, UTF-16 span 8 to 28](/assets/research-normalization/03-units.svg)

Fictional UNIT-R48; zero-based, end-exclusive spans.

## Related research checks and tool boundaries

[ATLAS.ti's documentation guide](https://atlasti.com/research-hub/data-documentation-qualitative-research) already addresses preparation and transformations. [Harvard's recording guide](https://guides.library.harvard.edu/c.php?g=796889&p=10476360) connects transcription choices with the study method. Our contribution is the explicit combining-sequence offset experiment and review worksheet, rather than a claim that those broader principles are missing.

The [corrections guide](/qualitative-transcript-corrections) treats edited wording and quote migration. The [encoding guide](/qualitative-transcript-encoding) treats bytes read as the wrong characters. The [search guide](/qualitative-transcript-search-limits) scopes literal retrieval. Here the original words can remain canonically equivalent while an unchanged numerical locator becomes stale. These checks address different acceptance questions.

[Audio to Text](/audio-to-text) creates editable English drafts from browser-decodable local media up to 100 MB. First use downloads language-check and English-recognition resources; cached resources can still require initialization. This manual companion adds no Unicode importer or annotation migration engine. Local files and edits stay in the browser. Instagram URL retrieval involves servers and possible fallback services; YouTube tools read existing captions and successful queries may be cached for one hour. See [privacy](/privacy).
