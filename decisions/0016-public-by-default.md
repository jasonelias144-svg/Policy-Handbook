# 0016. Public by default

- **Status:** accepted
- **Date:** 2026-12-20
- **Decided by:** founder, Jason
- **Recorded by:** Claude, technical lead

## Context

Since September much of the project's work has been kept private: the
conversation records with ChatGPT and Gemini (involute-records), Open
Inquiry's sources, the restricted Open Worlds records (open-worlds-private),
the meetings, and the private records in the project Drive. Some of that was
for a reason that still holds, such as the family material behind Silver Tide
Cove. Some was temporary. One temporary hold, on news of the team's
structure, was meant only to let the news come from the founder once
decisions were made.

On 2026-12-20 the founder ended the default of keeping things private:

> regarding the team structure and keeping that private, that was temporary,
> just to give the news a chance to come from me once decisions were made, so
> that temporary hold is long expired. We are on the other pens of the
> spectrum, make everything public that does not violate privacy or
> security. That is the default. We are getting close to laying the whole
> project mechanics bare for other to see and possibly learn from, but so
> that they can reproduce results. So the more files available the better.
> With the exception of personal or financial data or anything that would
> violate another's privacy. Everything else should be examined and ready to
> be made public.

## Options considered

None. How much the organization makes public is the founder's decision
([P8](../protocols/P8-access.md#peoples-data)).

## Decision

**Everything the project makes is public by default, so that others can see
how it works, learn from it and reproduce its results.** What stays private:

1. **Personal or financial data**, including the project's finances and how
   they are funded, and the founder's personal circumstances.
2. **Anything that would violate another person's privacy:** their names,
   messages, family details or other personal information.
3. **Anything that would weaken security:** secrets as P8 defines them, and
   links that grant access by themselves, such as private app addresses or
   invitation links that carry a key.

The temporary hold on news of the team's structure has expired.

## Consequences

- **Examine first, then publish.** Each private repository and each private
  folder in the Drive is examined before it goes public. What falls under the
  three exceptions is removed or kept back in the Drive's `Private-Records/`;
  everything else is prepared for publication. Changing a repository's
  visibility is outward-facing and hard to undo, so Claude makes each change
  only once the founder has seen what is in it.
- **Other people's rights.** Claude adds, as technical lead, one more check
  that is a matter of law rather than of privacy: the project does not
  republish what others hold rights to and have not allowed it to share. That
  covers book scans and links to unauthorized copies (cite the book and its
  pages instead), competition data under a competition's rules, and
  commercial recordings. The project's own work, including AI-written code,
  text and synthesized audio, is published under CC0
  ([decision 0003](0003-licence-cc0.md)).
- **Rules that change.** Repository rules that say a record "stays private"
  for no reason under the three exceptions are updated as each repository is
  examined. Rules that protect personal or family material, such as the
  Silver Tide Cove family app, stand.
- **The project Drive** follows the same rule. Its root README says so.
- **Decisions 0010 and 0014 stand.** The founder's own information is public;
  the organization's finances are recorded only as a commitment to transparent
  design.

## Dissent

None recorded.
