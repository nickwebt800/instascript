# Concurrent Transcript Corrections: Keep Both Reviewers' Changes

Canonical: <https://instascript.app/qualitative-concurrent-transcript-edits>

Compare both edited copies with their shared starting version before replacing a research transcript. Saving the later copy can discard an earlier correction, even when the reviewers changed different passages. Keep competing edits unresolved until an authorized review decides what belongs in the next version.

[Download concurrent-edit worksheet (CSV)](/data/qualitative-concurrent-transcript-edits-worksheet.csv)

This qualitative research transcription companion uses fictional text to demonstrate lost edits and a conservative three-way comparison. No participant, recording, speech recognizer or listening check is involved. It provides a practice script and worksheet; InstaScript does not gain a shared editor or automatic merge service.

## Why two finished copies are not one combined review

Two reviewers can each return a complete document based on the same older draft. Each returned file contains that person's changes alongside unchanged older wording. Replacing the whole working document with whichever file arrived last does not combine their work. A newer save time describes a file event; it does not establish that the file contains all earlier corrections or that its wording is better supported.

The [ATLAS.ti documentation guide](https://atlasti.com/research-hub/data-documentation-qualitative-research) already describes retaining sources, preparation and adjustments. The [Harvard recording guide](https://guides.library.harvard.edu/c.php?g=796889&p=10476360) connects transcription choices with research method and describes manual revision of automated text. Our contribution is the explicit three-copy counterexample below, rather than a claim that change records or collaboration are new ideas.

## Our lost-edit control: two different cues

MERGE-R40 begins with three authored cues: C01 is We waited by the board. C02 is I left at six. C03 is The door was open. The shared starting version is BASE-V1. Reviewer A's fictional copy changes C01 to We waited by the noticeboard. Reviewer B's copy changes C02 to I left at seven. Both keep the other cues exactly as they were in BASE-V1. These are proposed replacements without a recording behind them.

Choosing B's entire copy retains seven in C02 but restores board in C01. Choosing A's entire copy retains noticeboard but restores six. This happens even though the changes are in separate cues and the reviewers never propose competing words for one cue. A comparison of only A and B can identify differences, but it cannot identify which values were unchanged from their common starting point without that baseline or equivalent reliable history.

The executed exercise compares each cue with all three versions. For C01, B matches the base and A differs, so it records left_only and carries A's words as a candidate. For C02, A matches the base and B differs, so it records right_only. C03 matches everywhere and is unchanged. The resulting candidate set retains both proposals. Every approval remains pending, and listening is explicitly not_performed.

![Two returned copies can each omit the other edit](/assets/research-concurrent-edits/01-wide.svg)

This control establishes what happened to our strings under whole-copy replacement. It does not establish that noticeboard or seven is what anyone said. A technical comparison can preserve a proposal while leaving its evidential status unresolved. The distinction matters when a team otherwise treats a successfully saved document as a completed transcription review.

## Our conflict control: preserve both candidates

The second construction keeps A's noticeboard proposal but gives B a different replacement for the same C01: We waited by the message board. Both differ from the base and from each other. The script records conflict, retains all three strings and supplies no combined candidate. It does not choose the last file, the longer phrase or a seemingly more plausible object.

Our comparison is intentionally conservative at the cue level. Two edits to different words inside the same cue still count as a conflict if both full cue strings differ. A more detailed merge might be technically possible, but this exercise does not attempt character alignment or infer whether two changes are semantically compatible. Preserve enough surrounding context and the permitted source locator for the reviewer who will make that decision.

The worksheet names the shared base, both returned versions, cue, old wording, each proposal, comparison status, source-review task and decision. A conflict should have an owner and a next action. In this fictional case there is no recording to inspect, so no listening result can honestly close it. Use the [reviewer handoff guide](/qualitative-reviewer-handoff) to carry that unresolved decision; receipt of the task remains separate from resolution.

## Our controls: agreement, deletion and cue identity

If both returned copies contain the same changed string, the exercise records same_change. This means equality of text, not independent agreement after listening. Reviewers might have copied from one another, shared the same mistaken source or made the same unsupported edit. Our fixture records no real review activity and leaves approval pending even in this matching case.

A blank string is also a change in this fixture. If A blanks C03 while B retains the base text, the comparison carries the empty string as a candidate without approving its removal. If B instead changes C03 to The door was closed., deletion and revision conflict. Do not let a missing value silently stand for an unchanged cue. Record the intended removal and its review separately.

![Classify changes before approving a new version](/assets/research-concurrent-edits/02-wide.svg)

The runner rejects copies with a different set of cue identifiers. Splitting, combining or renumbering cues needs an explicit mapping before this toy comparison can be used. It also assumes the supplied base really is the common starting version. The script cannot authenticate that claim. A wrong baseline, reused cue ID or omitted source can make a mechanically consistent result misleading.

## Reproduce and record the decision

Download the [Python exercise](/data/qualitative-concurrent-transcript-edits-reproduce.py) and [saved output](/data/qualitative-concurrent-transcript-edits-example.json). Python 3 runs embedded strings with standard-library modules, reads no external files and makes no network request. Eighteen assertions cover separate-cue changes, whole-copy loss, a conflicting cue, matching proposals, blanking, deletion versus revision, missing identifiers, reversed input roles and preservation of the base.

The [Git book's merging chapter](https://git-scm.com/book/en/v2/Git-Branching-Basic-Branching-and-Merging) explains the technical use of two branch snapshots and a common ancestor, followed by conflicts needing resolution. Our script borrows that comparison idea but is not Git's merge algorithm, a test of research software or a validated reconciliation protocol. It operates on exact whole-cue strings. Passing its assertions says nothing about speech accuracy or a research finding.

After an authorized decision, retain the base, both proposals, chosen wording and rationale under the project's access rules. Create an identifiable next transcript version, then use the [correction guide](/qualitative-transcript-corrections) to review affected quotations and codes. That later quotation-migration task is distinct from preserving concurrent edits before producing the revised text.

## InstaScript boundaries

[Audio to Text](/audio-to-text) creates editable English drafts from browser-decodable local media up to 100 MB. MP3, WAV, M4A, OGG, MP4, MOV and WebM support depends on actual browser decoding. First use loads language-check and English-recognition resources; cached resources can still require initialization. This companion adds no accounts, authenticated reviewer assignments, cloud transcript history or automatic reconciliation.

Local files and subtitle edits stay in the browser. Public Instagram lookup uses servers and possible fallback services. Separate YouTube tools retrieve existing caption tracks; successful queries may be cached for one hour. See [privacy](/privacy) for the route-specific boundaries. Practice publicly with the invented strings only, and keep private study material in its approved environment.
