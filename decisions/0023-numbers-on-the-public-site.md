# 0023. Numbers on the public site

- **Status:** accepted
- **Date:** 2026-12-21
- **Decided by:** founder, Jason
- **Recorded by:** Claude, technical lead

## Context

The first homepage study (Muse's midpoint design, in review for
Open-Project-Site) showed a dozen project figures in tiles and cards: Bricks
laid, a model's version and parameter count, the length of a run, page and
record counts. Its claims pass found several overstated. The same day, Glion's
Honest Crucible v4 needed five independent reviews before four small figures
were worded honestly. On 2026-12-21 the founder set the rule, in his words:

> As a rule, we should not report numbers in the site, but save those for the
> project files and the daily reports. But any number we post will be treated
> as if it were a scientific claim. We are not selling anything. We rely on no
> funders to keep happy. We have no incentive to exaggerate, or even show off.
> We should only post the most modest results, and those should be tested
> throughly and the testing method and results should be found so the any
> number we do post. But the default is to keep numbers internal. Describe
> what we are doing objectively. We can post numbers comparing our own models
> to each other. But not to other models. We are not competing. We are
> available for collaboration and cooperation and coordination but not
> competition. So let's be modest about all results and only post numbers that
> are heavily tested transparently, and even then, they should only be internal
> comparisons numbers or actual architectural specs with verifiable numbers of
> parameters. Those numbers should be visible. Either way, default is to not
> post numbers. We do not want to mislead that we think we are further along
> than we are.

## Decision

1. **The public site posts no numbers by default.** It describes what the
   project is doing, objectively, in words. Numbers belong in the
   repositories and the daily digest, beside their methods.
2. **Two kinds of number may appear, and only after heavy, transparent
   testing:**
   - **comparisons between our own models**, such as one MycoNet variant
     against another;
   - **architectural specifications**, such as a parameter count, that anyone
     can verify from a published file.

   Each one links to its testing method and results, so a reader can find
   both from the number.
3. **No comparisons with other models or other people's work.** We are not
   competing. That covers rival baselines inside our own benchmarks and
   competition scores and leaderboards.
4. **Modest by default.** Where a result can be stated more or less strongly,
   the site states it less strongly, as the project's reviews found it.

## How the technical lead applies it

These are the technical lead's readings of the rule, for the founder to
correct:

- **Dates, stage numbers and version names are identifiers, not
  measurements.** They may appear in text ("since 2001", "stage 014", "NeuroMod
  v144"), but not as headline figures or tiles.
- **Counts that describe the record**, such as pages, records, links, Bricks
  or hours of a run, are numbers under the rule and stay off the site by
  default.
- **A reported figure nobody has verified**, such as NeuroMod v144's
  parameter count, is not a verifiable specification, and stays off.
- **"Heavily tested"** means at least what [the evidence
  standard](../standards/evidence.md) asks of a measured result, plus an
  independent review ([P4](../protocols/P4-review.md)) of the wording the site
  will use.
- **Scope.** The rule names the site. Announcements, once the outreach hold
  lifts, are expected to follow it too. That is for the founder to confirm
  then.

## Alternatives considered

- **Numbers with evidence labels** (the site's first rule, "every project
  figure … carries its status"). Replaced: a label beside a figure on a
  homepage still reads as a claim of progress.
- **No numbers at all, ever.** Not chosen: the founder allows internal
  comparisons and verifiable specifications, after heavy testing.

## Consequences

- Open-Project-Site's rules (its `AGENTS.md`) follow this decision. The next
  homepage version drops the figures in the midpoint study's tiles and cards.
- The chief of staff, who builds the site, and every collaborator who
  proposes site content, work to it.
- The evidence standard is unchanged. It still governs every number in the
  repositories and reports.

## Dissent

None recorded.
