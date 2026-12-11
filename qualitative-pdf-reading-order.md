# Can PDF Text Extraction Change an Interview's Turn Order?

Canonical: <https://instascript.app/qualitative-pdf-reading-order>

Yes. A PDF can look correctly ordered while a text extractor returns its turns in another sequence. Keep the original file and compare the extracted passage order with the intended reading order before coding or quoting. Counting the same words or turns does not establish that their relationships survived.

[Download PDF review worksheet](/data/qualitative-pdf-reading-order-worksheet.csv)

This qualitative research transcription companion supplies two fictional PDFs, actual extraction results and a manual review worksheet. It adds no PDF importer, OCR service or repair feature to InstaScript. No interview recording, participant material or listening review was used.

## What an attractive page cannot establish

A page's visible arrangement and an extractor's returned text are different outputs. The locations where text is painted need not match the sequence in which an extraction route returns it. A successful export therefore needs a content check as well as a layout check. This matters when a research answer becomes separated from its preceding question.

[ATLAS.ti's documentation guide](https://atlasti.com/research-hub/data-documentation-qualitative-research) already covers recording transformations and preparation history. Its [summary guidance](https://atlastihelp.helpscoutdocs.com/article/731-how-to-use-ai-summaries-in-atlas-ti) also warns that computers may misinterpret PDF text structure. Our contribution is a small reproducible example of order loss, not a claim that the general warning is missing.

## Our fictional page: four numbered turns

ORDER-R45 contains four authored lines. T01 asks where somebody waited. T02 places the wait by the west door. T03 asks what happened next. T04 describes moving to the courtyard. The I and P tags are fictional roles supplied by the author. No voice, identity or spoken wording was verified.

Both practice files place these numbered turns in one vertical column, with T01 at the top and T04 at the bottom. The instructions explicitly request top-to-bottom reading. The question-and-answer relationships are deliberately simple so a reviewer can inspect the complete sequence without guessing how to navigate a complicated layout.

The control PDF draws its turn blocks in the order T01, T02, T03, T04. The second PDF draws the same blocks at the same coordinates, but issues them in the sequence T03, T01, T04, T02. The blocks do not overlap. Their visible locations, text and styling are unchanged. This is a deliberately constructed content-stream difference, not a damaged file or a reported failure in a research application.

![The same visible numbered page can yield different extracted sequences](/assets/research-pdf-order/01-wide.svg)

## Our actual extraction and rendering results

We generated both one-page files with ReportLab 4.4.9 and read them with pypdf 6.21.4. The default extraction returned T01, T02, T03, T04 for the control. For the second file, it returned T03, T01, T04, T02. All four complete authored utterances remained in both returned strings, and every turn identifier occurred once.

That preservation is an important control. The failure is not an empty extraction or a missing answer. It is a change in relationships. In the returned second sequence, the next-event question precedes the location question, while the courtyard response precedes the west-door response. An analyst who treated adjacency as evidence of the original dialogue would be using a different sequence.

Counting four turns in each output passes. Comparing the collection of turn identifiers also passes. Neither comparison checks their order. Comparing the complete ordered identifier list with the declared reading sequence catches the change. The fixture's explicit identifiers make that check easy; many real transcripts will need a different approved reference and direct review.

We separately rendered both complete pages with the same Poppler renderer at the same size. The resulting PNG file hashes matched exactly, and both pages were visually inspected. The PDF file hashes differ. This establishes identical rendered output under that particular renderer and configuration, alongside different default extraction results. It does not establish pixel equality in every PDF viewer or equivalence of every property in the two files.

## Our second route: a scoped layout-mode control

Calling pypdf with extraction_mode set to layout returned T01, T02, T03, T04 for both files. In this authored single-column fixture, that route retained the intended order. It is a positive control for these files and this installed version, not a universal repair method or a comparison of research products.

Do not convert that result into a rule that sorting text by page coordinates always reconstructs dialogue. Multi-column pages, side notes, rotated text and other structures require their own checks. Our PDFs have no structural tag tree and no form annotations. We did not test tagged-document reading order, accessibility tools or any screen reader.

The two routes also demonstrate why a changed extraction setting belongs in a handoff record. A colleague needs to know which output was actually reviewed. Retain the exact source version, extraction tool and version, mode, output artifact and order-check result. A familiar filename or an attractive preview cannot substitute for that record.

![Compare ordered passages, not only the amount of extracted text](/assets/research-pdf-order/02-wide.svg)

## Our manual worksheet: check the receiving route

The worksheet separates source version, PDF page, intended passage sequence, extractor and version, mode, observed sequence, receiving application, saved-copy check and decision. Leave an untested receiving application pending. Do not label an entire transcript reviewed because the first four turns or a selected page happened to match.

For permitted practice material, inspect the page and compare the actual extracted question-and-answer sequence. If you import that text elsewhere, inspect the destination as well. If a saved artifact is part of the handoff, reopen it and check again. Record the extent of the review and any unresolved regions. These receiving-application and save/reopen trials were not executed for this article.

If order differs, return to the retained source and investigate the real conversion route. Keep any proposed reordered copy separate and review the proposed relationships. The declared T01-to-T04 order belongs to this teaching fixture; a script cannot establish the conversational sequence of an unknown research document by inventing numbered turns.

## Reproduce the twenty checks

Download the [Python runner](/data/qualitative-pdf-reading-order-reproduce.py), [saved JSON results](/data/qualitative-pdf-reading-order-example.json), [control PDF](/data/qualitative-pdf-reading-order-control.pdf), [permuted PDF](/data/qualitative-pdf-reading-order-permuted.pdf) and [worksheet](/data/qualitative-pdf-reading-order-worksheet.csv). The runner creates two fixed-name fictional PDFs in its selected output directory. It accepts no study-file input and makes no network request. Its documented dependencies are ReportLab and pypdf; the recorded versions appear in the JSON.

Twenty assertions check the extracted sequences, retained utterances, counts, layout-mode control, one-page structure and repeatable fixture construction. Rendering equality was checked separately and is recorded here; the public extraction runner does not render or certify accessibility. [pypdf's extraction documentation](https://pypdf.readthedocs.io/en/stable/user/extract-text.html) describes its modes. [W3C's PDF reading-order technique](https://www.w3.org/WAI/WCAG22/Techniques/pdf/PDF3) addresses logical structure in tagged PDFs; it does not validate our untagged fixture or turn this test into a conformance assessment.

## Related checks and InstaScript boundaries

The [topic-order guide](/qualitative-transcript-topic-order) preserves source relationships when an analyst deliberately rearranges material. This exercise instead detects an extraction route that changes a displayed sequence. The [HTML hidden-text guide](/qualitative-transcript-hidden-text) addresses retained content in an HTML handoff, and the [plain-text handoff guide](/qualitative-plain-text-handoff) explains which context an export can lose. These are separate checks.

[Audio to Text](/audio-to-text) creates editable English drafts from browser-decodable local media up to 100 MB. Browser decoding determines actual support for MP3, WAV, M4A, OGG, MP4, MOV and WebM. First use loads language-check and English-recognition resources; cached resources can still require initialization. InstaScript does not accept a research PDF as a transcription input through this guide.

Local files and subtitle edits remain in the browser. Public Instagram URL fetching involves servers and possible fallback services. YouTube tools retrieve existing captions; successful queries may be cached for one hour. See the [privacy policy](/privacy). This component experiment measures neither speech accuracy nor transcription speed.
