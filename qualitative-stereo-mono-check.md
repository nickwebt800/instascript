# Can a Stereo Interview Lose Sound When Mixed to Mono?

Canonical: <https://instascript.app/qualitative-stereo-mono-check>

Yes. Averaging stereo channels can reduce or cancel content when the channels contain opposing signals. Preserve the original file and compare its channels with the derived mono copy before interpreting missing transcript content. A quiet mix does not establish that a participant was silent.

[Download the channel-review worksheet (CSV)](/data/qualitative-stereo-mono-check-worksheet.csv)

## Check the conversion before interpreting the transcript

For qualitative research transcription, the recording used by a recognizer may be a derived representation of the original file. Channel averaging combines the sample values at each frame. It is different from retaining a separate transcription input for each channel. The result can preserve some relationships and remove others. Missing words in an automatic draft have many possible causes; channel cancellation is one possibility to investigate, not a diagnosis from text alone.

[Harvard Library's recording guide](https://guides.library.harvard.edu/c.php?g=796889&p=10476360) emphasizes audio capture and manual revision. [ATLAS.ti's interview transcription guide](https://atlasti.com/guides/interview-analysis-guide/interview-transcription) discusses checking a draft against its recording. Neither passage validates our exercise. The [Audacity manual on inversion](https://manual.audacityteam.org/man/invert.html) explains cancellation when identical audio is combined with its polarity inverse. That established signal principle motivates the controlled arithmetic below.

## Our synthetic exercise: two nonzero inputs and a zero mean

MIX-R34 consists entirely of authored numeric samples. It contains no participant, interview, recording, speech, recognizer output or listening review. Eight numbers form the left input: zero, one-half, one, one-half, zero, minus one-half, minus one, minus one-half. The right input contains the exact negative of each left value. At every position, their sum is zero, so their two-channel average is zero.

Both inputs have a root mean square amplitude of approximately 0.612372 in this arbitrary numeric scale. Their averaged output has a root mean square amplitude of zero. These values describe the supplied arrays only. They are not measured microphone levels, audibility thresholds, sound pressure levels or recognition scores. Eight illustrative samples are not an audio-quality benchmark.

![Nonzero synthetic inputs can have a zero average](/assets/research-stereo-mono/01-wide.svg)

The runner uses the arithmetic mean across equal-length channels. This mirrors the averaging rule visible in InstaScript's current audio extraction code, but the runner is an independent Python implementation. It does not execute the browser decoder or the application function. We checked the source separately; reproducing the numeric output is not an end-to-end application test.

A transcript made from the zero-valued average could not recover these input arrays from that average alone. Numerous different pairs can yield the same result. This is the exercise's information-loss point. It does not establish what a recognizer would output or whether an actual recording contains phase cancellation. Keep those questions open until an appropriate permitted source check supplies evidence.

## Our controls: identical, silent and partly opposing channels

The identical-channel control places the same eight values on both sides. Averaging leaves them unchanged. This guards against a misleading conclusion that every stereo-to-mono conversion removes sound. What matters is the relationship between the supplied channels, not the stereo label by itself.

The silent-right control uses the original left values and eight zeros on the right. Averaging produces one-half of each left value. Its root mean square amplitude is approximately 0.306186. That reduction is not complete cancellation. The exercise supplies no rule that decides whether speech at a reduced level would remain intelligible or transcribe correctly.

The partial-opposition control puts minus one-half of each left value on the right. The resulting mean is one-quarter of the left value, with root mean square amplitude approximately 0.153093. Real channels need not be perfect inverses. However, this selected relationship is an authored example, not evidence about how frequently an interview recording has this problem.

The single-channel control returns the original input unchanged. All five cases preserve their eight frame positions and produce finite numbers. Sixteen executed assertions check these properties and the declared arithmetic relationships. They check no language detection, speaker identity, word accuracy or research conclusion.

## Our worksheet: preserve the source and name the check

Keep an original recording reference and source version. Record the channel count only if actually established, then name the conversion rule and derived-copy reference. Separate channel review from mix review: listening to a stereo source does not document a check of the specific averaged input, and inspecting a waveform does not establish what was said.

![Preserve the source and record channel and mix checks separately](/assets/research-stereo-mono/02-wide.svg)

The worksheet begins with pending review states. Replace them only with a record of work actually performed. If the source is unavailable, the difference stays unresolved. Do not fill a missing observation with silence, consent, agreement, refusal or a guessed phrase. Do not overwrite the retained source to make a derived copy look complete.

A channel is not automatically a person. Two microphones may capture the same speaker, several people may share a channel, and a recorder may store duplicate mono information in two channels. Keep channel identifiers separate from speaker labels until evidence supports a relationship. This worksheet documents a technical comparison; it does not perform diarization or certify speaker attribution.

## How can I reproduce the arithmetic?

Download the [Python runner](/data/qualitative-stereo-mono-check-reproduce.py) and [saved inputs and results](/data/qualitative-stereo-mono-check-example.json). Run the script with Python 3. It uses the standard library, makes no network requests and requires no media or private transcript. Compare the printed cases and sixteen assertion names with the saved JSON. The supplied numeric samples are public practice material.

This question concerns a transformation inside one recording. The [overlapping-recordings guide](/qualitative-recording-overlap) instead maps two file clocks. The [pause guide](/qualitative-transcript-pause-measurement) distinguishes subtitle display gaps from measured acoustic pauses. Neither a file-clock map nor a subtitle gap identifies a channel-averaging problem.

## What does InstaScript support here?

The current shared transcription flow decodes media in the browser and averages decoded channels before English language checking and recognition. It does not expose a channel selector, separate-channel transcript export, polarity diagnosis or automatic repair. This guide adds a manual worksheet only. Preserve your permitted source and use an appropriate audio workflow if separate channel inspection is needed.

[Audio to Text](/audio-to-text) makes editable English drafts from browser-decodable local media up to 100 MB. MP3, WAV, M4A, OGG, MP4, MOV and WebM support depends on browser decoding. First use downloads language-check and English recognition resources; cached resources may still require initialization. A successful decode or fluent draft does not certify completeness.

Local files and edits stay in the browser. Public Instagram fetching uses servers. YouTube tools retrieve existing captions and may cache successful queries for one hour. See [privacy](/privacy) for those routes. Keep participant details and restricted recording references out of public search engines and practice materials.

## Does reducing volume undo earlier clipping?

Channel averaging and amplitude limiting are different operations. The [clipped-recording review](/qualitative-clipped-recording-review) uses two distinct synthetic peak arrays to show why making an already limited copy quieter cannot identify its lost original peaks. Keep the operation sequence and wording review separate.

![Retain the source and document processing before a wording decision](/assets/research-clipped-recording/02-narrow.svg)

Synthetic CLIP-R35; no audio or recognition test.
