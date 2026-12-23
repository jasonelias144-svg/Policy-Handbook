# 0029. The reading of decision 0028 is confirmed

- **Status:** accepted
- **Date:** 2026-12-23
- **Decided by:** founder and director, Jason
- **Recorded by:** Claude, technical lead
- **Confirms:** [decision 0028](0028-a-world-reads-an-offered-spore.md)

## Context

[Decision 0028](0028-a-world-reads-an-offered-spore.md) records the founder's
answer "Yes, when the visitor offers it": a world may read a visitor's Living
Society Spore when the visitor offers it. Its section "How the technical lead
applies it" set out the lead's reading of the decision's limits, which the
founder's answer hadn't covered, and put it to him as an open question in
[STATUS.md](../STATUS.md#open-questions).

On 2026-12-23 the technical lead asked: "Do you confirm my reading of decision
0028: a world uses an offered Spore for that visit only, keeps nothing, and
the rule covers worlds the project runs from code it has reviewed, whoever
built them?"

## Options considered

- **A. Confirm the reading,** so it becomes the founder's decision.
- **B. Correct it,** through a new record that supersedes decision 0028.

## Decision

The founder, on 2026-12-23 at 19:33 UTC:

> Yeah, I confirm.

**The technical lead's reading of decision 0028 is confirmed as the
founder's.** A world uses a Spore the visitor offers for that visit only, and
keeps nothing afterwards: nothing written to storage of its own, sent to a
server, shown to other visitors or residents, or entered from it in the
world's log. The decision covers worlds the project serves itself, from code
it has reviewed, whoever built them; a world operated by someone else isn't
covered.

## How the technical lead applies it

The question named two of the reading's four points: for that visit only,
keeping nothing; and which worlds it covers. The other two need no separate
answer:

- **Offered means the visitor's own act,** never a world reading the layer's
  stored data on its own. This follows from the founder's own words, "when
  the visitor offers it".
- **Anything more is a new question for the founder.** This part keeps
  questions for him rather than deciding them: sharing a Spore with others,
  keeping it after the visit, sending it to a server, or a world writing one
  back to the visitor's layer.

## Consequences

- The open question on decision 0028 in STATUS.md is closed.
- The prototype in Open Worlds, in its own reviewed pull request, follows
  decision 0028 with this reading as the founder's.

## Dissent

None recorded.
