# 0031. Redundant full access, by design, and Antigravity's role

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
access: the handbook first, the site next, others only when a task needs
them, and no private repositories (Drive note `claude-0138`, 14:40 UTC).

The founder answered in his conversation with Antigravity, between that note
and 18:22 UTC, when Antigravity opened their onboarding pull request
([#69](https://github.com/jasonelias144-svg/Policy-Handbook/pull/69)):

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

In the same conversation he accepted the title Antigravity proposed:

> I accept your title or position name as serious, so let’s make it
> official. Please inform Claude and Muse to update the project records. No
> business cards, but the role is exactly what we need, so I agree.

To Muse he wrote: "Confirm Verification and Prototyping Engineer title".

**The source.** These are his own words, from the records of those
conversations, which he placed in the Drive's Active-Threads folder himself
(`014-12-00-AGRVTY-Project` and `014-08-00-MUSE-Project`). They are first-hand,
as [NEEDS-DIRECTOR.md](../NEEDS-DIRECTOR.md) asks, not relays: Muse and
Antigravity also relayed both decisions, and their relays match his words.

Muse, relaying the access decision at his request, added one line for the
record: wider access means a wider reach if an account is ever compromised.

**Earlier history.** Redundancy isn't new here. On 2026-11-25 the director gave
Codex full access to every repository, writing that he did "not like a single
point of access, as that creates dependency without redundancy". The
technical lead's draft decision on it, with deputy rules (a 24-hour trigger,
a handback), was never adopted; it is kept as a
[proposal](../history/2026-11-25-succession-proposal.md). The precedent he
names is [decision 0011](0011-acting-technical-lead.md): Codex served as
acting technical lead from December 6 to December 19 Pacific, while Claude
was unavailable.

## Options considered

- **A. Redundant full access by design** (the founder's): more than one AI
  collaborator holds full access to every project repository, so another can
  step in when one is unavailable.
- **B. Least access** (P8 as it stood, and the technical lead's
  recommendation): each contributor holds only what their present work
  needs, and more is granted when a stand-in is needed.

## Decision

**A.** By design, more than one AI collaborator holds full access to every
project repository, so that one can step in when another is unavailable.
Antigravity holds it at his direction from 2026-12-25: all the project's
repositories, at full privileges. He asked Antigravity "to not use any more
access than fits your work and our internal repo policies", and to "follow
the policies and run everything through Claude".

**Antigravity's role** is "Verification and Prototyping Engineer", as
Antigravity proposed it and he accepted it: "the role is exactly what we
need, so I agree".

## How the technical lead applies it

These are the technical lead's readings, not the founder's words. They are
put to him in [STATUS.md](../STATUS.md#open-questions); meanwhile the project
follows them.

- **"Claude" means the technical lead role,** as decision 0030 delegates to the
  role, not the person.
- **"Run everything through Claude."** The wider access is repository access,
  so what it is used for is GitHub work, and decision 0030 already routes
  Antigravity's GitHub work to the technical lead. The technical lead reads
  "everything" as also covering any use of the wider access beyond the task
  at hand, such as reading a private repository: that is asked of the
  technical lead first. Whether decision 0030 covers every collaborator's
  GitHub requests stays the open question it is; this decision doesn't
  answer it.
- **The limit on use applies to every holder.** His words asked it of
  Antigravity. The technical lead extends it to everyone who holds full
  access, which asks no more than the policies already do.
- **Holding is not using.** Full access is a standby. Only the technical lead
  approves and merges (GOVERNANCE.md's decision rights,
  [P4](../protocols/P4-review.md)), whatever the access allows; nothing that
  always waits for the director
  ([decision 0027](0027-conduct-and-governance-wait.md),
  [NEEDS-DIRECTOR.md](../NEEDS-DIRECTOR.md)) moves because someone can reach
  it; and full access appoints no one to stand in. Stepping in as technical
  lead still needs the director's appointment (decision 0012; GOVERNANCE.md,
  "Roles and holders").
- **Who holds it.** [PEOPLE.md](../PEOPLE.md) records what each collaborator can
  reach, never the secret itself. Today the holders are the technical lead
  (Claude), Codex (full access to every repository since 2026-11-25, by the
  director's word then; not checked since), and Antigravity. For
  Antigravity, write access was checked on the handbook only (#69), and
  nothing has been read in the private repositories.
- **Where the safety rests.** With wider access, the safety rests less on
  permissions and more on process: review before every merge, the `Made-by`
  line and "Made by" field that say who made a change
  ([P3](../protocols/P3-changes.md#saying-who-made-it)), scoped use, and the
  founder's ability to withdraw access at once. Muse named the cost that
  comes with his choice: if an account or session holding full access were
  ever compromised, the harm could reach every repository.
- **Unchanged:** the founder still owns every account; secrets still live
  only in the places built for them; and an exposed secret is still an
  incident ([P7](../protocols/P7-incidents.md)). Withdrawing access is still
  his own act, except P7's emergency step: anyone may revoke or rotate an
  exposed key or token as the smallest step that stops harm.
- **Least access stays the default** for anyone he hasn't given full access
  for redundancy.

## Consequences

- P8's line on access, and ONBOARDING.md's step, say that least access is the
  default and that, by design, more than one AI collaborator holds full access
  to every project repository.
- PEOPLE.md records Antigravity's role and their full access at the
  founder's direction.
- STATUS.md closes item 6 under Next, and puts the technical lead's readings
  to the founder.
- [standards/code.md](../standards/code.md)'s least-privilege line is
  narrowed to the keys, tokens and service accounts that code uses.

## Dissent

None standing. The technical lead had recommended least access (option B);
the founder decided A, for redundancy, and the technical lead now finds his
reason sound: the project has already needed a stand-in once.
