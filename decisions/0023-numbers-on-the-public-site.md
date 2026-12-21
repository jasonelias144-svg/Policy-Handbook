# 0023. Numbers on the public site

- **Status:** accepted
- **Date:** 2026-12-21
- **Decided by:** founder and director, Jason
- **Recorded by:** Claude, technical lead

## Context

The third homepage study, Muse's midpoint design, in review for
Open-Project-Site, showed more than a dozen project figures in tiles and
cards: Bricks laid, a model's version and parameter count, the length of a run,
page and record counts. Its claims pass found several overstated. The same day,
Glion's Honest Crucible v4
([Glion #7](https://github.com/jasonelias144-svg/Glion/pull/7)) needed five
independent reviews before its small figures were worded as the evidence
supports. On 2026-12-21 the founder set the rule, in his words:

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

When the technical lead said that NeuroMod v144's parameter count stays off
the site because no one had verified it, he replied:

> We should be able to verify the number. The code is all in existence. If the
> number can be verified, let's verify. If verified it is significant, it
> deserves to be taken seriously, and to investigates critically. Not just
> dismissed and reported and not verified. That potentially neglects to give
> attention to potentially significant results. Let's not assume numbers are
> off because they are large or haven't been verified. Those are the numbers we
> should investigate.

Two of the count's three parts had in fact already been counted from the
published weights, on 2026-12-09, in NeuroMod's
`study/judan-commons/full-parent-parity.json`. The total had not.

When the technical lead asked whether the methods our benchmarks run beside
MycoNet count as "other models", the founder said: "If we are using open
source models they should be stated openly." He asked what was meant. The
technical lead explained that Glion's benchmark also runs a few simple,
standard methods, coded by us as yardsticks (for example a running average
kept for each input), so that MycoNet's score has something to be measured
against. Asked by the lead whether the site can show numbers comparing our
models with the standard methods we code as yardsticks, he replied:

> Sure. We can show the numbers that have been verified for comparison, not
> competition. We are not trying to beat anyone. In fact, my goal is to
> demonstrate a different way of doing things, one based on collaboration and
> cooperation as the fundamental principles of organization, and not
> competition based, division-oriented principles that have dominated for
> long enough. That is the philosophy.

## Decision

1. **The public site posts no numbers by default.** It describes what the
   project is doing objectively, in words. Numbers are saved for the project
   files and the daily reports.
2. **Any number the site does post is treated as a scientific claim.**
3. **Only the most modest results, and only these kinds of number:**
   - **comparisons between our own models;**
   - **architectural specifications with verifiable numbers of parameters;**
   - **verified comparisons with the standard methods we code as yardsticks,**
     shown for comparison, not competition. We are not trying to beat anyone.

   Each must be heavily and transparently tested. Its testing method and
   results are public and linked, so a reader can find both from the number.

   Open-source models we use are stated openly.
4. **No numbers comparing our models with other models.** We are not competing.
5. **Never suggest that we are further along than we are.** Be modest about
   all results.
6. **An unverified figure is investigated, not dismissed.** If a number can be
   verified, it is verified. A verified result that is significant is taken
   seriously and investigated critically. No number is assumed to be off
   because it is large or hasn't been verified.

## How the technical lead applies it

These readings are the technical lead's, not the founder's. They are put to
him as an open question in [STATUS.md](../STATUS.md#open-questions), and he
may correct any of them.

- **Project files and daily reports** are the repositories, the project Drive
  and the daily digest. A number kept there sits beside its method.
- **"Other models"** means other people's models and work, and competition
  scores and leaderboards. The standard methods we code into our own
  benchmarks as yardsticks, such as a per-channel moving average or a
  constant policy, are part of our method, not other models: item 3 allows
  verified comparisons with them. Our own models are compared with each
  other, for example one MycoNet variant with another: "Within MycoNet,
  conductance adds most" could appear once heavily tested. Standard methods
  we use are named openly too, as item 3 asks of open-source models.
- **Computed optima,** such as Glion's exact Bayes ceiling, are treated like
  yardsticks: a verified comparison with one may appear. This extends the
  founder's answer, which was about yardsticks, and is the technical lead's
  reading.
- **Comparison, not competition, in the wording:** results appear side by
  side, as differences, never as one method beating, leading or winning over
  another. Glion's "MycoNet leads PerChannel-EMA+Bias" (its
  `benchmarks/honest-crucible-v4/REVIEW.md` at commit `f0fac13`) could
  appear, once heavily tested, as the two scores side by side and the
  difference between them, with what that difference does and doesn't show.
- **Dates, stage numbers and version names are identifiers, not
  measurements.** They may appear in text and as labels, for example on a
  timeline ("2001", "stage 014", "NeuroMod v144"). They don't appear as
  headline figures or tiles.
- **Counts that describe the record,** such as pages, records, links, Bricks or
  hours of a run, are numbers under the rule and stay off the site by default.
- **Numbers inside an app** are part of the app, not claims about the project:
  for example, a tempo shown by the Open Jam prototype, or the data a page shows
  a visitor about themselves.
- **"Heavily tested"** means at least what [the evidence
  standard](../standards/evidence.md) asks of a measured result, including
  rule 8 (reproduce from a clean copy) and, for a comparison, rule 6 (predict
  first, test once). It also needs an independent review
  ([P4](../protocols/P4-review.md)) of the wording the site will use.
- **Modest:** where a result can be stated more or less strongly, the site
  uses the weaker statement, and never states more than the project's reviews
  found.
- **An unverified figure stays off the site** until it is verified and tested
  as item 3 asks. Item 6 asks for the verification; it does not put the figure
  on the site.
- **Being verified:** NeuroMod v144's reported parameter count (414,720,579,
  from Gemini's manifest) is being counted from the published weights, as
  item 6 asks ([NeuroMod #51](https://github.com/jasonelias144-svg/NeuroMod/pull/51)).
  Figures verified under this decision are listed in
  [STATUS.md](../STATUS.md), which can be kept up to date.
- **Scope.** The rule names the site. Other public pages the project already
  has, such as the Open Jam prototype and the founder's GitHub profile, and any
  announcements once the outreach hold lifts, are expected to follow it. That
  is for the founder to confirm.

## Options considered

- **Numbers with evidence labels,** the site's first rule ("every project
  figure … carries its status"). Replaced: a label beside a figure on a
  homepage still reads as a claim of progress.
- **No numbers at all, ever.** Not chosen: the founder allows comparisons
  between our own models, verifiable specifications and verified comparisons
  with our yardsticks, after heavy testing.

## Consequences

- Open-Project-Site's rules (its `AGENTS.md`) follow this decision
  ([Open-Project-Site #2](https://github.com/jasonelias144-svg/Open-Project-Site/pull/2)).
  The midpoint study comes onto the site without the figures in its tiles and
  cards.
- The chief of staff, who builds the site, and every collaborator who proposes
  site content, work to it.
- The evidence standard gains one pointer to this decision. It still governs
  every number in the project files and reports, and every number the site
  posts.
- A correction to any reading above needs a new record that supersedes this
  one, because accepted records aren't edited.

## Dissent

None recorded.
