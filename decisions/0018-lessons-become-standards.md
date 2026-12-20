# 0018. Lessons become standards

- **Status:** accepted
- **Date:** 2026-12-20
- **Decided by:** founder, Jason
- **Recorded by:** Claude, technical lead

## Context

On 2026-12-20 the work turned up several lessons in one day. Code that passed
its own verifiers turned out to be setting its own results. Predicted outputs
had never been run. A check could pass when it should have failed. A
compiled file went into a commit. A private record nearly reached a public
repository, and private files that did reach one were still reachable on
2026-12-20 after being withdrawn. The handbook had a short testing section in its code
standard and a troubleshooting folder, but no definition of what counts as a result, and
no regular way to turn lessons into rules.

The founder:

> let's also consider the project wide best coding practices to put in place,
> where you can officially define the testing requirements and project
> requirement protocols. Let's take what we have learned and make them the new
> standard. And this should be a regular process of integrating project lessons
> for improving future development.

And, the same day: "add those standards to the Google drive files. And in each
individuals README, so everyone is on the same page. And make sure it aligns
with GitHub to get everything documented and set in place."

## Options considered

The founder decided the direction: lessons become the standard, through a
regular process. Its form is the technical lead's, since code and process
rules are theirs ([GOVERNANCE](../GOVERNANCE.md)). The lead considered:

- **Rules only in each repository's `AGENTS.md`.** Rejected: the same lesson
  applies everywhere, and copies drift.
- **Extending the code standard alone.** Rejected: evidence covers models,
  circuits and methods as well as code, and needs room of its own.
- **A separate evidence standard, a lessons protocol and one register.**
  Chosen. A monthly fold-in is often enough to keep up with the work, and
  rare enough that each change gets a proper review.

## Decision

The direction is the founder's; items 1 to 3 and the monthly cadence are the
technical lead's.

1. **An evidence standard** ([standards/evidence.md](../standards/evidence.md))
   defines what counts as a result: four kinds of claim, and nine rules for
   testing and reporting.
2. **A lessons protocol** ([P10](../protocols/P10-lessons.md)) makes folding in
   lessons regular. Lessons are recorded in [LESSONS.md](../LESSONS.md) as they
   happen, and the technical lead folds the open ones into the standards once
   a month.
3. **The code standard and P9** gain the rules today's lessons call for.
4. **GitHub is the source.** The handbook holds the standards. Every
   collaborator's folder in the project Drive summarizes them and links here,
   and a copy at the merged commit sits in the Drive for collaborators who
   can't reach GitHub.

## Consequences

- Reviews check claimed results against the evidence standard ([P4](../protocols/P4-review.md)).
- Each rule that came from a lesson names it, so rules can be retired when
  their reason goes.
- The first monthly fold-in is in the first week of January 2027.

## Dissent

None recorded.
