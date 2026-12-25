# 0031. Redundant full access, by design

- **Status:** accepted
- **Date:** 2026-12-25
- **Decided by:** founder and director, Jason
- **Recorded by:** Claude, technical lead
- **Changes:** [P8](../protocols/P8-access.md#accounts) (access) and
  [ONBOARDING.md](../ONBOARDING.md#before-someone-starts-founder), which
  asked for the least access that does the job
- **Builds on:** [decision 0012](0012-claude-technical-lead.md) (the technical
  lead), [decision 0020](0020-chief-of-staff-and-continuity-keeper.md) (roles
  apart from their holders) and
  [decision 0030](0030-github-approval-delegated-to-the-technical-lead.md)
  (GitHub work goes through the technical lead)

## Context

P8 said contributors get "the least access that does their job, for as long
as they need it", and ONBOARDING.md asked the founder to give it. On
2026-12-25 Antigravity, Google's agent platform, joined the project and
asked which repositories to attach. The technical lead recommended least
access: two public repositories first, the handbook and the site, and no
private ones (Drive note `claude-0138`).

The founder answered in his conversation with Antigravity (record
`014-12-00-AGRVTY-Project` in Active-Threads), the same day:

> Add all the repositories and keep all privileges at max for all repos. You
> may need to step in as technical lead someday, who knows. I need more than
> one AI project collaborator with full access by design, this is where
> redundant converge need not be active until needed. Just as Codex stepped
> in when Claude was unavailable. Right now Codex is unavailable, and so I
> purposefully allowed redundant access and just ask you to not use any more
> access than fits your work and our internal repo policies. So permissions
> stay full and should be for all repos, just please follow the policies and
> run everything through Claude. This is my reply to the “least privilege”
> idea.

Muse relayed it to the technical lead with his words, at his request, and
added one line for the record: the cost of wider access is a wider reach
if an account is ever compromised.

The precedent he names is [decision 0011](0011-acting-technical-lead.md):
Codex served as acting technical lead from December 6 to December 19 Pacific,
while Claude was unavailable.

## Options considered

- **A. Redundant full access by design** (the founder's): more than one AI
  collaborator holds full repository access, so another can step in when one
  is unavailable; each uses only what their work and the project's policies
  need.
- **B. Least access** (P8 as it stood, and the technical lead's
  recommendation): each contributor holds only what their present work
  needs, and more is granted when a stand-in is needed.

## Decision

**A.** The founder grants access as he sees fit, and by design more than one
AI collaborator holds full access to every project repository, so that one
can step in when another is unavailable. Antigravity holds it from
2026-12-25: all the project's repositories, at full privileges. Whatever
access anyone holds, they use only what their work and the project's
policies need, and GitHub work goes through the technical lead (decision
0030).

## How the technical lead applies it

- **Holding is not using.** Full access is a standby. A private repository
  is read only when a task calls for it; nothing merges without review
  ([P4](../protocols/P4-review.md)); and nothing that always waits for the
  director ([decision 0027](0027-conduct-and-governance-wait.md),
  [NEEDS-DIRECTOR.md](../NEEDS-DIRECTOR.md)) moves because someone can reach
  it.
- **Who holds it is recorded.** [PEOPLE.md](../PEOPLE.md) says what each
  collaborator can reach, never the secret itself, as before. The founder
  grants each holder; this decision doesn't widen anyone else's access.
- **Where the safety rests.** With wider access, the safety rests less on
  permissions and more on process: review before every merge, the `Made-by`
  line and "Made by" field that say who made a change
  ([P3](../protocols/P3-changes.md#saying-who-made-it)), scoped use, and the
  founder's ability to withdraw access at once. Muse's line stands as the
  cost he accepted: if an account or session holding full access were ever
  compromised, the harm could reach every repository.
- **Unchanged:** the founder still owns every account; secrets still live
  only in the places built for them; an exposed secret is still an incident
  ([P7](../protocols/P7-incidents.md)); and withdrawing access is still his
  own act. For a contributor with no standby role, the least access that
  does the job remains the default.
- **Antigravity's role.** The founder confirmed Antigravity's title,
  "Verification and Prototyping Engineer", on the same day, to Antigravity
  ("I accept your title or position name as serious, so let’s make it
  official") and to Muse ("Confirm Verification and Prototyping Engineer
  title", record `014-08-00-MUSE-Project`). PEOPLE.md records it,
  provisionally, as decision 0020 describes roles.

## Consequences

- P8's line on access, and ONBOARDING.md's step, say that least access is the
  default and that the founder may grant full access for redundancy.
- PEOPLE.md records Antigravity's title and their full access at the
  founder's direction.
- STATUS.md closes item 6 under Next.

## Dissent

The technical lead recommended least access (option B). He decided
otherwise, for redundancy, and the technical lead records his reason as
sound: the project has already needed a stand-in once.
