# Does Hiding HTML Text Remove an Identifier from a Research Transcript?

Canonical: <https://instascript.app/qualitative-transcript-hidden-text>

No. Hiding words with CSS or the HTML hidden attribute can leave those words in the file delivered to a recipient. For qualitative research transcription, inspect the actual copy intended for sharing and keep disclosure review pending until its contents and context have been checked. A clean-looking screen is insufficient evidence of removal.

[Download artifact-review worksheet (CSV)](/data/qualitative-transcript-hidden-text-worksheet.csv)

This guide concerns an HTML handoff, not Word or PDF redaction. It supplies a fictional file-content exercise and a manual worksheet, not an anonymisation service or certification. No participant, recording, private transcript or human review is involved.

## Our controlled example: seven authored HTML fragments

HIDE-R37 uses the invented marker FICTIONAL-CEDAR-37. It is an exercise token, not a person or project identifier. Each fragment contains a short research-note label. The variations change where the token is stored, so we can inspect the file text separately from text returned by a parser. The construction supplies the answer; it does not estimate how often real research files leak information.

The first fragment places the marker in a span styled with display:none. The second uses a span with the hidden attribute. Both source strings still contain the marker. Python's standard-library HTMLParser returns its character data in both cases because the parser does not evaluate page styles or visibility. This is an observation about those supplied strings and that parser, not a test of clipboard behavior, assistive technology or browser search.

The removal control replaces the entire marker-bearing span with an explicit identifier-removed placeholder. The exact marker is absent from both its source and parsed text. That establishes a narrow result for this control only. It does not establish that the remaining wording, context or associated files are suitable to share.

![Seven authored fragments separate presentation, stored bytes and parsed text](/assets/research-hidden-text/01-wide.svg)

## Our counterexamples: one search can miss retained information

The comment-only variant retains the marker inside an HTML comment. It appears in the source string but not in the character-data output collected by our parser. The attribute-only variant places it in a data-original attribute. Again, the source contains it and the text collector omits it. Checking only collected body text would miss both locations in this exercise.

The encoded variant replaces the marker's first letter with a numeric character reference. An exact search for the complete marker in the raw string now fails. Parsing with character-reference conversion enabled reconstructs the marker. This gives the opposite outcome: absence from a literal source search is insufficient evidence that the supplied character sequence cannot be recovered. The fixture is deliberately tiny and does not attempt comprehensive encoding detection.

Finally, the indirect-detail control contains no marker but retains an invented description: employment at the only violet observatory. No such observatory or person is asserted to exist. The phrase simply demonstrates a field outside the token check. A project-specific contextual review still has work to do even after a named token is absent. Our script leaves every disclosure-review state pending, including the removal control.

## Our worksheet: inspect the exact handoff artifact

Start with a project-safe artifact reference, version and format. Name the copy actually intended for the recipient. Record which inspection was performed: file contents, parsed text, a rendered view or another declared scope. Do not write that all content was checked when only one literal token was searched. Keep actual private terms and restricted source mappings inside the project's approved environment.

For this fictional worksheet, the source-marker, parsed-marker, context-review and release-decision fields all begin pending. If you run the supplied exercise, you may replace the first two fields with the reported observations for its artificial fragments. Keep the contextual and release fields pending. The script cannot approve a release, establish consent or judge whether a combination of details identifies someone.

If an intended release copy still contains information that should not be sent, prepare a separate copy through the project's approved process and inspect that resulting artifact again. Keep a permitted source and a restricted change record under the actual retention arrangements. Do not treat a cosmetic adjustment, a changed filename or a successful export as evidence that unwanted contents disappeared.

![Record artifact, inspection scope and unresolved release decision separately](/assets/research-hidden-text/02-wide.svg)

## Reproduce the observations

Download the [Python exercise](/data/qualitative-transcript-hidden-text-reproduce.py) and [saved result](/data/qualitative-transcript-hidden-text-example.json). Run the Python file with a standard Python 3 installation. It uses embedded fictional strings and HTMLParser, accepts no study-file path and makes no network request. Its sixteen assertions cover the retained marker, comment and attribute omissions, encoded-string counterexample, removal control and pending review states. Compare the printed JSON with the saved result. These checks establish consistency for HIDE-R37, not the safety of a real handoff.

No browser rendering, research application export, screen reader, clipboard, Word, PDF, archive, backup or server deletion behavior was measured. We have not built a sanitizer. A generalized scanner would require its own design and evaluation; adapting this token check would not make it one.

## Sources and related review questions

The [HTML Standard](https://html.spec.whatwg.org/multipage/interaction.html#the-hidden-attribute) describes hidden as a presentation state and explains that hidden elements can remain active. That specification supports the distinction between hiding and removing. It does not validate our research worksheet.

[ATLAS.ti's formatting guide](https://atlasti.com/guides/interview-analysis-guide/transcription-formatting) discusses pseudonyms, metadata and anonymisation. [UK Data Service guidance](https://ukdataservice.ac.uk/learning-hub/data-producer-support/preparing-data-for-sharing-and-reuse/anonymising-data-and-protecting-participants/) treats privacy protection as a combination of technical measures, participant communication and access governance. Neither source is evidence that our fictional removal control is anonymous.

The [source-locator guide](/qualitative-source-locators) addresses separately protected mappings. The [anonymisation-meaning guide](/qualitative-anonymization-meaning) addresses preserving analytical distinctions when choosing replacements. The [derived-copy guide](/qualitative-transcript-derived-copies) addresses copies made elsewhere. This exercise asks a narrower artifact question: what remains inside this HTML copy after a presentation change?

## InstaScript boundaries

[Audio to Text](/audio-to-text) makes English drafts from browser-decodable local files up to 100 MB. MP3, WAV, M4A, OGG, MP4, MOV and WebM support depends on browser decoding. First use loads model resources; cached resources can still require initialization. Local files and subtitle edits stay in the browser. InstaScript does not add HTML redaction, identifier scanning, disclosure approval or authenticated review history through this worksheet.

Public Instagram lookup involves servers and possible fallback services. The separate YouTube tools retrieve existing caption tracks and may cache successful queries for one hour. Read the [privacy explanation](/privacy) for route-specific details. Use only the embedded fictional material for this practice.
