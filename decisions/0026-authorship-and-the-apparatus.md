# 0026. Authorship and the apparatus

- **Status:** accepted
- **Date:** 2026-12-23
- **Decided by:** founder and director, Jason
- **Recorded by:** Claude, technical lead

## Context

[Decision 0025](0025-judan-the-first-scientific-study.md) makes publication
the goal of the Judan study. The major machine learning venues and journals
don't accept an AI system as an author; a human author answers for
everything in the paper. The technical lead asked the founder who would be
author of record, with two options: the founder as author of record, the
collaborators' work described by who wrote what
([decision 0008](0008-credit-is-authorship.md)); or a project report in Open
Inquiry with no one named as author. The founder replied, on 2026-12-23:

> We should find a way to provide my name as the paper's human author of
> record as long as we are always clear that I would be the author by reason
> of being the only human, and much requires an actual human out here to make
> it official. We can call me the only author if they do not allow for
> official AI authors. That's fine. Mine will be the only name, but in the
> abstract and page 1 and every other page we describe how we actually
> operate and so I am the "author", but not the only collaborator. Thoughts?

The technical lead first read "every other page" as a short line on every
page. The founder explained, the same day:

> Yes, but what I mean is that every page that describes what we have done
> will include the "tools" or "equipment" or "devices" used in the experiment,
> for lack of better language. Every collaborator is more than just an
> individual conducting an experiment, they are a part of the functional
> apparatus that is the project. We have no more equipment, no more
> infrastructure, no instruments, no labs, no supercomputers, not even a
> laptop computer. So mention of all the apps used is both a description of
> the project organization and project mechanics, these are one and the same.
> Thoughts?

The technical lead noted that the apps change their models without notice,
and some don't say which model they run. The founder replied, the same day:

> Excellent point on the models. I have observed these changes over time and
> can definitely distinguish between a number of versions or models for all
> apps. Here is my thought: for the sake of any experiments, we meticulously
> record all such details, including the iPhone version and iOS version and
> the versions of each app, in addition to the model types. Yes, for the
> experiments, we provide all information, even the specs on the model types
> and whatever else is freely and publicly available. This is written now,
> but may be read somewhere or at sometime where much of what is familiar
> will not be familiar then. So we should provide as much information as
> possible, with the mind towards future historians, which, is a way of
> considering long term accountability which has shaped much of how I keep
> and have always kept records for 25 years. Thoughts?

## Decision

1. **The founder's name is given as the paper's human author of record,** as
   long as the project is always clear that he is the author by reason of
   being the only human, and that much requires an actual human to make it
   official.
2. **Where a venue doesn't allow AI authors, his is the only name.**
3. **In the abstract, on page 1 and on every other page, the paper describes
   how the project actually operates:** he is the "author", but not the only
   collaborator.
4. **Every page that describes what was done names the "tools",
   "equipment" or "devices" used: the collaborators and their apps.** Every
   collaborator is more than an individual conducting an experiment: they are
   part of the functional apparatus that is the project, which has no other
   equipment, so naming all the apps used describes both the project's
   organization and its mechanics, which are one and the same.
5. **For any experiment, all such details are recorded meticulously,** and
   all of it is provided: the iPhone version and iOS version, the version of
   each app, the model types, and the specs of the model types and whatever
   else is freely and publicly available. As much information as possible is
   given, with future historians in mind, since what is written now may be
   read somewhere or at some time where much that is familiar now will not
   be: a way of considering long-term accountability.

## How the technical lead applies it

These readings are the technical lead's, put to the founder as an open
question in [STATUS.md](../STATUS.md#open-questions). He may correct any of
them, through a new record that supersedes this one.

- **What being author of record means:** the venues hold the author
  responsible for the whole paper. Before anything is submitted, the
  founder receives the full draft with the evidence for each claim, and
  nothing goes out that he hasn't read and can stand behind. This matches his
  own rule that faults, unlike credit, "can fall upon the project as a whole,
  or myself" ([decision 0008](0008-credit-is-authorship.md), where "negative
  results" means faults, not a result showing no effect).
- **How the work is described:**
  - a sentence in the abstract, and a note on page 1, saying who the
    collaborators are and that the founder is author of record as the
    project's only human;
  - a section on how the work was done, giving each collaborator's part by
    who wrote what, as decision 0008 asks;
  - the venue's AI-use and contribution statements, filled in to match;
  - wherever the paper says what was done, it names which collaborators and
    apps did it, as item 4 asks; the founder's clarification replaces the
    lead's first reading, so no running line on each page is needed;
  - a list of the apparatus in the methods: each collaborator and the app they
    work in, with the dates used, and the app's version and the model it runs
    where the app shows them; what each app could reach (the Drive, GitHub, the
    web) and the app's limits (file sizes, no internet); the founder's phone as
    the project's only device ("I am doing all my work from my phone", he wrote
    on 2026-12-21), with no phone number or device identifiers; the providers'
    servers and the cloud machines where the models and code actually run,
    recorded as the compute; and the files he carries between apps that can't
    reach each other. Where an app doesn't disclose its model or version, the
    paper says so, since that limits how exactly others can repeat the work.

  His role is described as it is: he proposed and directed the study and
  answers for the paper. Venues such as NeurIPS and ICML ask that AI used as
  part of the method be described in the methods or experimental setup, in
  enough detail to repeat it; ICML also asks for a separate AI disclosure
  statement, covered above.
- **The apparatus record (item 5):**
  - written at the time of each session, not reconstructed later: a dated
    record of the phone's model and operating-system version, each app's
    version, and the model each app shows, read from what the phone and the
    apps display; the founder supplies what only his phone shows, and each
    collaborator records their own sessions;
  - what a collaborator says about which model they are isn't taken as the
    model's identity, since a collaborator can be mistaken about it; only
    what the app or its metadata shows counts as the identity, and anything
    else is recorded with its source;
  - a change noticed during a study is recorded when it is noticed,
    including the founder's own observations of a model changing, labelled
    as his observations;
  - each public specification is cited with the date it was read; a dated
    copy and its SHA-256 are kept in the project's records, since pages
    change and disappear, and the copy is published only where its licence
    allows;
  - the paper says in plain words what each app is and how it was used, for
    a reader who knows none of today's products, with dates in UTC;
  - no serial numbers, phone numbers, account IDs or other identifiers; the
    phone's About screen shows them, so only the details needed are
    transcribed from it, or a screenshot is cropped to them.
- **Choosing a venue:** a venue is chosen only after reading its current rules
  on authorship and on AI-written text, since some limit how much of a paper
  AI may write. Where review is anonymous, the author's name in the abstract
  and on page 1 is withheld in the submitted version and given in full in the
  final one; the collaborators are still described, as far as the venue's
  rules on anonymity allow. At least one venue for AI-written research has
  accepted AI authors:
  [Agents4Science](https://agents4science.stanford.edu/call-for-papers.html)
  in 2025 required an AI as sole first author; people could be co-authors.
  If such a venue fits, the founder may choose to name the collaborators
  there. Where and whether to submit is his decision.

## Options considered

- **A project report in Open Inquiry with no named author.** Not chosen: the
  founder chose to give his name so the paper can be published at a venue.
- **Listing the AI collaborators as authors.** Not possible at the major
  venues, which don't accept AI authors.

## Consequences

- Where a venue doesn't allow AI authors, the paper names one author, the
  founder.
- Every paper describes the collaborators' work in its abstract, on its
  first page, in a section of its own, and wherever it says what was done,
  with a list of the apparatus in its methods.
- Before submission, the founder reads the whole paper and its evidence.
- Every experiment keeps a dated apparatus record from its first session,
  and the paper and its release provide all of it.
- A correction to any reading above needs a new record that supersedes this
  one, because accepted records aren't edited.

## Dissent

None recorded.
