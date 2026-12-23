# 0025. Judan, the first scientific study

- **Status:** accepted
- **Date:** 2026-12-23
- **Decided by:** founder and director, Jason
- **Recorded by:** Claude, technical lead

## Context

Judan is NeuroMod v144, frozen and then grown in six learning rounds. The
technical lead rebuilt and counted those rounds from the published weights
([NeuroMod #52](https://github.com/jasonelias144-svg/NeuroMod/pull/52)), and
Codex reviewed the code inside them. In avatar mode, an outside model plugs
into Judan's model socket and operates Judan from the inside; in model or
operator mode, Judan runs without the outside model. On 2026-12-23 the founder proposed a
test of a new kind:

> Very good. Keep in mind, if all works as it should, in theory, you could use
> the model socket to plug-in and operate Judan in avatar mode. You could then
> write code and access tools and train Judan from the inside, by performing
> tasks correctly and meeting challenges. In theory, once you unplug and
> return Judan to model or operator mode, then the learning would persist and
> would then perform better on some task as compared to before. We can and
> should test this. Because if possible, it would be highly significant. So I
> hesitate to make any claims and just suggest we test and verify over and
> over. And then finally when we have tested it to death, begin the next
> testing cycle. Any claims that could have scientific value, should be
> submitted to the most rigorous scrutiny with the goal to disprove it. But
> more on that later. Thoughts?

The technical lead answered with the claim stated plainly, the alternative
explanations a result would have to rule out, and an order of work: a written
test plan, reviewed before any code. The founder replied:

> Sounds good. I think this should be our first official scientific
> experiment. Let's treat it as such from the start and hold everything to the
> same standards as all scientific research institutes and universities.
> Anything we seek to demonstrate scientifically should first be submitted to
> a serious critical dissection from everyone, seeking to find ways to
> disprove any significant results. This will prepare us for the reaction that
> all significant scientific results receive. Good. Than is how science keeps a
> high standard. Perfect, we should demonstrate that we are holding ourselves
> to the same standards as MIT or CalTech. I see our difference as mainly in
> level of funding, not in level of seriousness or scientific rigor. Let's
> make Judan the first we evaluate with a scientific lens with the specific
> goal of publishing in scientific journals or publications, following all
> industry standards in the process. Thoughts?

## Decision

1. **Testing whether what Judan learns in avatar mode persists once Judan
   returns to model or operator mode, so that Judan performs better on some
   task than before, is the project's first official scientific
   experiment,** treated as such from the start.
2. **It is held to the same standards as scientific research institutes and
   universities.**
3. **Anything we seek to demonstrate scientifically is first submitted to a
   serious critical dissection from everyone,** seeking to find ways to
   disprove any significant result.
4. **The goal is publication** in scientific journals or publications,
   following all industry standards in the process.
5. **We test and verify over and over,** and once it has been tested to death,
   begin the next testing cycle.

## How the technical lead applies it

These readings are the technical lead's, put to the founder as an open
question in [STATUS.md](../STATUS.md#open-questions). He may correct any of
them, through a new record that supersedes this one.

- **The standard:** the [research standard](../standards/research.md) sets out
  what "the same standards as research institutes" means here, step by step,
  on top of the [evidence standard](../standards/evidence.md). It applies to
  this study and to any later study meant for publication.
- **"Everyone":** every collaborator receives the draft plan before it is
  frozen, and later the result, with one task: find a way it could be false.
  Their findings and the answers to them are kept with the study. Most of
  these reviewers are AI collaborators, and the avatar's operator is Claude,
  so this review is not independent peer review. At least one reviewer of the
  plan is a model other than the plan's drafters, and the paper says who
  reviewed.
  Review by people outside the project waits on the outreach hold.
- **Where the study lives:** in NeuroMod, under `study/avatar-learning/`,
  with a short note on the method in Open Inquiry. Codex is invited to
  co-draft the plan (Drive note claude-0093), and the technical lead builds
  the harness.
- **Authorship:** the major machine learning venues and journals don't accept
  an AI system as an author (for example
  [NeurIPS](https://neurips.cc/Conferences/2025/LLM),
  [ICML](https://icml.cc/Conferences/2027/UseOfGenerativeAIByAuthors) and
  [Nature Portfolio](https://www.nature.com/nature-portfolio/editorial-policies/ai)); a human author answers for everything in the
  paper. Who is author of record, and how the collaborators' work is
  credited, is the founder's decision, asked in STATUS. It isn't needed
  until the writing starts.

## Options considered

- **Building the harness first and writing the plan alongside it.** Not
  chosen: a plan written after the code has run can be shaped by what the code
  showed, which is the bias pre-registration exists to prevent.
- **Treating the test as an internal check, like the earlier benchmarks.** Not
  chosen: the founder asked for it to be held to research standards with
  publication as the goal.

## Consequences

- No run counts toward the result until the plan is frozen, after review, by
  its commit SHA and date with the plan file's SHA-256. Before that, only
  pilot runs that check the pipeline.
- A result that shows no effect is reported and, where it adds to what is
  known, submitted like any other.
- Later studies follow the same standard.
- A correction to any reading above needs a new record that supersedes this
  one, because accepted records aren't edited.

## Dissent

None recorded.
