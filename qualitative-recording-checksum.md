# Do Different Recording Checksums Mean Different Interview Audio?

Canonical: <https://instascript.app/qualitative-recording-checksum>

No. Different whole-file SHA-256 checksums establish that the supplied file bytes differ; they do not locate the difference or show that spoken words changed. For qualitative research transcription, record the artifact and comparison scope before deciding whether two recordings can share a transcript or source locator. Matching sample bytes also need their playback parameters.

[Download comparison-scope worksheet (CSV)](/data/qualitative-recording-checksum-worksheet.csv)

This guide supplies synthetic non-speech WAV constructions and a blank comparison worksheet. No interview, participant, private transcript, human listening review or speech-recognition measurement is involved. InstaScript does not provide a recording-comparison service through this page.

## Our file comparison: a container change without a sample change

HASH-R38 begins with 8,000 invented signed 16-bit values in one channel at 8,000 frames per second. The four-value pattern is zero, positive one thousand, negative one thousand, zero, repeated two thousand times. It is a numerical training signal, not speech or a recording of a person. Python writes these values into an in-memory PCM WAV file; no study-file path is accepted.

The base construction contains 16,044 bytes and has a declared duration of one second. Our exact-copy control has the same complete bytes, checksum, sample bytes and parameters. We compare the bytes directly as well as printing their digest. This control checks our construction; it does not authenticate an interview's origin or establish who recorded it.

Next we insert a four-byte synthetic payload in a RIFF JUNK chunk before the data chunk and update the RIFF size. The new container contains 16,056 bytes. Its whole-file SHA-256 differs from the base. Python's wave reader nevertheless returns identical PCM bytes, channel count, sample width, frame rate and frame count for these two supplied files. Their declared durations remain one second.

This is a concrete counterexample to interpreting every changed file checksum as changed audio samples. The extra container chunk accounts for the difference in this construction. We do not infer that any unexplained difference in a real recording is harmless metadata. Investigating a real pair requires its permitted files, their formats and a documented comparison; a digest alone does not identify the cause.

![Whole-file comparison and PCM comparison answer different questions](/assets/research-recording-checksum/01-wide.svg)

## Our controls: sample changes and playback interpretation

The third variation changes the value at frame index four thousand from zero to two thousand. The complete file size and playback parameters remain the same, while both the whole-file digest and the PCM digest change. A size-only comparison would miss this change. The exercise does not measure audibility or ask whether any word changed: there are no words in the constructed signal.

The fourth variation writes the original sample values with a frame-rate label of 16,000 instead of 8,000. The PCM bytes match the base exactly, but the declared duration is now half a second. The rate is part of how those samples are interpreted. Equal frame bytes without equal parameters would therefore give an incomplete account of this pair. This is a header-label variation, not a resampling operation or an audio restoration technique.

These cases create four separate observations: exact file copy; changed container with equal PCM and parameters; changed sample with equal parameters; and equal samples with changed rate. They deliberately keep the cause inspectable. They are not a comprehensive WAV validator, a perceptual similarity algorithm or a detector of duplicate interviews. Other formats and decoders need their own investigation.

## Our worksheet: name the comparison before the decision

Use a project-safe artifact reference and version for each side of a comparison. Record the algorithm and what bytes were supplied to it. A SHA-256 of an entire container and a SHA-256 of extracted sample bytes describe different inputs. Keep restricted filenames and storage locations inside the project's approved environment rather than placing them in a public worksheet.

Keep fields for whole-file comparison, sample scope, parameter scope, listening review and relationship decision. Our blank row leaves all observations and decisions pending. If you run HASH-R38, you can record its reported synthetic observations in a separate practice record. Do not mark the listening field complete: no listening has occurred. A successful script run cannot establish that a real transcript belongs to either file.

Before reusing a transcript against a different artifact, establish the permitted source relationship and check the relevant timing and wording. Preserve the original source reference under the project's actual retention arrangements. This worksheet neither authorizes deleting a source nor certifies a replacement. If the relationship remains unexplained, retain that unresolved state instead of treating an attractive filename, equal duration or checksum difference as a decision rule.

![Keep byte comparison, sample interpretation and source review separate](/assets/research-recording-checksum/02-wide.svg)

## Reproduce the observations

Download the [Python exercise](/data/qualitative-recording-checksum-reproduce.py) and [saved output](/data/qualitative-recording-checksum-example.json). Run the script with Python 3. It creates all five WAV byte strings in memory, uses standard-library wave and hashlib modules, reads no external file and makes no network request. Twenty assertions check the copy, chunk insertion, sizes, sample change, parameter change, durations and unperformed review states. Compare its printed JSON with the saved output.

The script reports declared PCM duration, not a stopwatch measurement. We did not test browser decoding, playback, MP3 or M4A conversion, recording-device behavior, speech identity, transcription accuracy or performance. The results apply to the embedded constructions and the declared parser scope. No hash is presented as proof of consent, authorship, anonymity or an independent listening check.

## Sources and related tasks

[Python's wave documentation](https://docs.python.org/3.13/library/wave.html) defines the PCM reader's frame and parameter interfaces. [Its hashlib documentation](https://docs.python.org/3.13/library/hashlib.html) explains digesting supplied bytes. These interfaces support the scope of our exercise; they do not validate research decisions. [ATLAS.ti's documentation guide](https://atlasti.com/research-hub/data-documentation-qualitative-research) connects processing records to their sources. Our additional contribution is this reproducible container/sample counterexample and its pending-decision worksheet.

For two recordings with overlapping interview times, use the [recording-boundary guide](/qualitative-recording-overlap). For timestamps after a cut, use the [edited-recording guide](/qualitative-edited-recording-timestamps). Those tasks concern clock relationships. This page concerns the scope of a file comparison before a relationship has been established.

## InstaScript boundaries

[Audio to Text](/audio-to-text) produces English drafts from browser-decodable local files up to 100 MB. MP3, WAV, M4A, OGG, MP4, MOV and WebM support depends on actual browser decoding. First use loads model resources; cached resources can still require initialization. This worksheet adds no checksum scanner, deduplication, waveform alignment or authenticated review history.

Local files and subtitle edits stay in the browser. Public Instagram lookup uses servers and possible fallback services. The separate YouTube tools retrieve existing caption tracks; successful queries may be cached for one hour. Read the [privacy explanation](/privacy) for these route-specific boundaries. Use only the embedded synthetic values for this practice.
