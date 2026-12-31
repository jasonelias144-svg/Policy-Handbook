# 0040. Time zones in the records

- **Status:** accepted
- **Date:** 2026-12-31 UTC (2026-12-30 Pacific)
- **Decided by:** founder and director, Jason
- **Recorded by:** Claude, technical lead
- **Changes:** [standards/writing.md](../standards/writing.md) (the line on
  dates and times, and "People"), [P8](../protocols/P8-access.md#peoples-data)
  (the founder's information); and adds his time zone to
  [decision 0010](0010-the-founders-information-is-public.md)'s list

## Context

A reviewer of a-mathematical-theory-of-opposites #21 noticed that the commits
GitHub makes when it merges a pull request under the founder's account carry a
Pacific offset in their author dates. The technical lead asked the founder how
to handle it. He answered, at 04:16 UTC on 2026-12-31:

> Do whatever makes the most sense to you. No need to change anything that
> causes no confusion, or if the correction of the confusion is simpler than
> correction of the cause. So you can leave it. And just make sure all such
> time-zone offsets are documented. By default, I will be speaking form
> [from] and have always been speaking within the PST. So any time related
> statements can be placed. […] Not sure it matters, but in case it does, the
> whole project has taken place in the same time zone.

The quotation is exact apart from the bracket "[from]", for the word he
evidently meant, and "[…]", where one sentence of personal detail is left
out. "PST" is read as Pacific Time, which is Pacific Daylight Time (`-07:00`)
while daylight saving time is in force.

## Options considered

- **Rewrite the history** so that every commit carries UTC. It would change
  the identifier of every commit from the first rewritten one on, which in
  all three repositories is the initial commit, and break links to them.
- **Leave the history as it is and document the offsets.** He left the
  choice to the technical lead, said "So you can leave it", and asked that
  the offsets be documented.

## Decision

- **A local time from the founder with no zone stated is Pacific Time.**
- **His time zone may appear in the records.** At 04:41 UTC he wrote: "Also, a
  time-zone is not a location, so I am fine with operating from PST, like much
  of the industry. Just wanted to be clear about that. I am ok with time
  zone." His location is another matter: at 04:38 UTC he wrote that he
  considers his current address and location a matter of privacy.
- **The records keep UTC.** Dates and times in the records stay in UTC, as
  the [writing standard](../standards/writing.md) already says, unless a
  local time is stated.
- **The offsets in the history stay as they are, and are documented here.**
  No history is rewritten. What the histories show, as checked on
  2026-12-31 in this handbook, SAIR-Lean-Kernel-Challenge and
  a-mathematical-theory-of-opposites:
  - Commits that GitHub makes under the founder's account carry a Pacific
    offset in their author date. These are the commits it makes when it merges
    a pull request (merge commits in SAIR-Lean-Kernel-Challenge, squash
    commits in this handbook and a-mathematical-theory-of-opposites) and the
    initial commit it makes when a repository is created.
  - The offset follows US daylight saving time: `-07:00` from the second
    Sunday in March to the first Sunday in November, and `-08:00` otherwise.
    In 2026 daylight saving time ended on 1 November at 09:00 UTC; in 2027
    it starts on 14 March.
  - The committer date of those commits carries the same Pacific offset,
    except on the squash commits from this handbook's #33 (`a8e0203`,
    2026-12-20 14:26 UTC) and a-mathematical-theory-of-opposites #16
    (`6b2ecd3`, 2026-12-21 11:17 UTC) onward, whose committer date is in UTC
    (`+00:00`). What sets the offset, an account setting or the browser at
    merge time, was not checked.
  - Commits made in Claude's sessions carry `+00:00`. A commit under the
    founder's name with `+00:00` in its author date was made in an agent's
    environment (Antigravity's, Codex's, and in one case Claude's own), and
    its `Made-by:` trailer says whose.

## Consequences

- Nothing is rewritten. A reader who sees `-07:00` or `-08:00` on a commit
  can read it as Pacific Time, by this record.
- The writing standard points here from its line on dates and times, and P8
  ("People's data") from its line on the founder's information.
- What else about the founder may appear in the records is for a separate
  decision, which he confirms.

## Dissent

None.
