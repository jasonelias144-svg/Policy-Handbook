# 0042. Model releases on Hugging Face

- **Status:** accepted
- **Date:** 2026-12-31
- **Decided by:** founder, Jason (that the process is recorded, the order of
  releases, and the card wording for Glion[MycoNet]); technical lead, Claude
  (the process itself, in P6, including holding each post for the founder's
  go: making something public is his under
  [decision 0016](0016-public-by-default.md), accounts are his under
  GOVERNANCE.md's decision rights, and for these packages he said "Let's
  leave them in the drive for now")
- **Recorded by:** Claude, technical lead

## Context

On 2026-12-31 the project prepared its first models for Hugging Face: Glion,
MycoNet and Glion[MycoNet], untrained, shared as they stand for others to
train (Glion #10, MycoNet #5). The founder asked to "record the process for
future builds". He also set the order: "So I would imagine starting with Glion and MycoNet. And later bringing in Mycelia and other project architectures. We'll save the NeuroMod release for last, even though the code is already in the repos, let's wait until we post the first NeuroMod model, probably some Judan version, or something along those lines, we can work to that point. So everything besides NeuroMod first." An independent check that day found that
Glion[MycoNet], as packaged, is a one-way composite: Glion's shell decides
which prompts MycoNet sees, and MycoNet inside it behaves exactly as MycoNet
alone. The founder had written: "But if this model composition:
Glion[MycoNet] does nothing to warrant being considered its own unique
architecture, we should say that. My thought was, theoretically, the
composite is a new architecture." The technical lead proposed "a one-way
composite architecture, not yet a coupled one", explaining that "The coupled
version is the one that could earn the name of a new architecture, if it
shows a measured ability neither part has alone". The proposal named that
wording in its body, and its closing question left out "architecture"
("Should I change the wording to 'a one-way composite, not yet a coupled
one'?"). The founder answered: "Yes, use the one-way composite wording".
The cards use the wording the body named, which keeps the word
"architecture" that he cares about; STATUS asks him to say if he meant the
shorter wording.

A survey of other fields' terms the same day found that "coupled" needs a
definition, since one-way coupling is still coupling in cybernetics and
physics. For a short time the cards said "a one-way composite, not yet a
two-way one"; review found that this changed the wording he had approved,
and it was restored, with "coupled" defined on the card as influence running
both ways. The survey also led to a feedback check beside the replay test,
and review to reporting wiring and ability as two labels.

GOVERNANCE.md lets the technical lead change protocols, and asks that a change
that alters how people work be noted in a decision record so the director sees
it. This is that record.

## Options considered

- **Leave the process in each repository's STATUS and the build script's
  docstring.** It was already there for the first release, but scattered
  across three repositories and a Drive README, with nothing to stop the next
  release from skipping a step.
- **A new protocol of its own.** Model releases are releases, and P6 already
  covers deploys, verification and rollback; a separate protocol would repeat
  it.
- **A section of P6 (chosen),** with a shared packaging tool in this handbook.

## Decision

P6 gains a section, [Model releases on Hugging Face](../protocols/P6-releases.md#model-releases-on-hugging-face):
what the model's repository holds, what a card says, how a package is built,
checked, staged on the Drive, posted, verified, recorded and taken down. Each
post, and the account it goes to, stays the founder's decision. A composed
model is a composite architecture, and its card gives two labels: its wiring
(one-way until a channel back is found and named, something the shell passes
to, or writes into, the inner model that depends on the inner model's
earlier answers; then coupled, meaning both ways) and its ability ("no new
ability measured" until a planned measurement shows one). It is called a new
architecture of its own only when it is coupled and meets the further
conditions in Glion's composition note, a measured new ability among them, a
criterion open for the founder. `tools/pack_hf_release.py` stages a built folder on the
Drive.

## Consequences

- Later releases, Mycelia and the other architectures first and NeuroMod
  last, follow one written process.
- Cards make no claim a test doesn't back; a composite's card says plainly
  how it is wired and whether any new ability has been measured.
- Applying decision 0023 to cards, with numbers that describe the code treated
  as specifications, is the technical lead's reading, open for the founder in
  STATUS.
- Posting needs write access to Hugging Face, which is the founder's to grant.

## Dissent

None.
