# 0040. Time zones in the records

- **Status:** accepted
- **Date:** 2026-12-31 UTC (2026-12-30 Pacific)
- **Decided by:** founder and director, Jason
- **Recorded by:** Claude, technical lead

## Context

A reviewer of a-mathematical-theory-of-opposites #21 noticed that the commits
GitHub makes when it merges a pull request under the founder's account carry
a Pacific offset in their dates. The technical lead asked the founder how to
handle it. He answered, at 04:16 UTC on 2026-12-31:

> Do whatever makes the most sense to you. No need to change anything that
> causes no confusion, or if the correction of the confusion is simpler than
> correction of the cause. So you can leave it. And just make sure all such
> time-zone offsets are documented. By default, I will be speaking form
> [from] and have always been speaking within the PST. So any time related
> statements can be placed. […] Not sure it matters, but in case it does, the
> whole project has taken place in the same time zone.

The quotation is exact apart from the bracket "[from]", for the word he
evidently meant, and "[…]", where one sentence of personal detail is left
out. "PST" is read as Pacific Time, which is Pacific Daylight Time (−07:00)
while daylight saving time is in force.

## Options considered

- **Rewrite the history** so that every commit carries UTC. It would change
  every merged commit's identifier and break links to them.
- **Leave the history as it is and document the offsets.** He chose this.

## Decision

- **A local time from the founder with no zone stated is Pacific Time.**
- **The records keep UTC.** Dates and times in the records stay in UTC, as
  the [writing standard](../standards/writing.md) already says, unless a
  local time is stated.
- **The offsets in the history stay as they are, and are documented here.**
  No history is rewritten. What the histories show, as checked on
  2026-12-31 in this handbook, the SAIR repository and
  a-mathematical-theory-of-opposites:
  - Commits that GitHub makes under the founder's account carry a Pacific
    offset in their author date. These are the commits it makes when it
    merges a pull request (merge commits in the SAIR repository, squash
    commits in this handbook and a-mathematical-theory-of-opposites) and the
    initial commit it makes when a repository is created.
  - The offset follows US daylight saving time: −07:00 from the second
    Sunday in March to the first Sunday in November, and −08:00 otherwise.
    In 2026 daylight saving time ended on 1 November at 09:00 UTC; in 2027
    it starts on 14 March.
  - The committer date of those commits carries the same Pacific offset,
    except on the squash commits made since 2026-12-20, whose committer date
    is in UTC (+00:00). What sets the offset, an account setting or the
    browser at merge time, was not checked.
  - Commits made in Claude's sessions carry +00:00. A commit under the
    founder's name with +00:00 was made in a collaborator's environment,
    and its `Made-by:` trailer says whose.

## Consequences

- Nothing is rewritten. A reader who sees −07:00 or −08:00 on a commit can
  read it as Pacific Time, by this record.
- The writing standard points here from its line on dates and times.

## How the technical lead reads it

- He did not say in so many words that his time zone is not private. The
  records already give dates in Pacific Time (decisions 0011, 0012, 0013,
  0015, 0022 and 0031, and PEOPLE.md), and he asked that the offsets be
  documented, which names it. At 04:23 UTC on 2026-12-31 he also wrote: "And
  those details are more concerns of anonymity than privacy." The technical
  lead reads his time zone as information that may appear in the records.
  How far that goes beyond the time zone is for a separate decision, which
  the founder confirms.

## Dissent

None.
