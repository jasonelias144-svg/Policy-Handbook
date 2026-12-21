# 0024. Cooperative language, stated once

- **Status:** accepted
- **Date:** 2026-12-21
- **Decided by:** founder and director, Jason
- **Recorded by:** Claude, technical lead

## Context

While deciding which numbers may appear on the public site
([decision 0023](0023-numbers-on-the-public-site.md)), the founder said his
goal is "to demonstrate a different way of doing things, one based on
collaboration and cooperation as the fundamental principles of
organization". In the same message, on 2026-12-21, he went on:

> Sooner should actively remove all language from our project records that
> could be interpreted as adversarial. Even if never intended as such, we are
> moving into the light of public scrutiny where your intention behind your
> words may never be known, but your words remain. We should be aware of how
> our language, all of it, could come across. I know we already do this, and
> take it seriously, but a public launch changes the ballgame, so let's be
> careful to consider these things and look over all language of the project
> that is public.

The technical lead counted the competitive and adversarial words in 15 of
the project's public repositories. Most of them are technical terms with
another meaning (a musical beat, a note's attack, an attacker in a security
threat model) or sit in verbatim records and preserved original releases. The
lead proposed four steps: record the principle in the writing standard; sweep
the project's own writing, repository by repository; add a check for new
writing; and leave verbatim records and preserved originals word for word,
with a short reader's note where a public edition is published. The lead
asked: "Should verbatim records and preserved original releases stay word for
word, with a reader's note added?" The founder replied:

> Sounds good. But we don't have to keep reminding that we are not competing,
> only comparing. We can state it once in the methodology and then follow it
> with our words and actions, thereby negating the need to explain what we are
> not doing. We don't need disclaimers everywhere. We can state our policy in
> the policy documents and follow that policy, and we should always be holding
> ourselves accountable to the very standards we claim to uphold. Those should
> be what we hold ourselves most strictly to, as they will be what others hold
> us to.

## Decision

1. **Language that could be interpreted as adversarial is removed** from the
   project's public language, even if never intended as such.
2. **The policy is stated once, and followed.** It is stated in the policy
   documents and the methodology. We follow it with our words and actions,
   without disclaimers explaining what we are not doing.
3. **We hold ourselves most strictly to the standards we claim**, because
   they are what others will hold us to.

## How the technical lead applies it

These readings are the technical lead's, put to the founder as an open
question in [STATUS.md](../STATUS.md#open-questions). He may correct any of
them, through a new record that supersedes this one.

- **"Records" and "Sounds good":** his first message says to remove such
  language from "our project records". His reply, "Sounds good", answered
  the lead's plan, which keeps verbatim records and preserved originals word
  for word; its "But" then dropped the reader's notes. So this decision reads
  "records" as the project's own writing.
- **Where it is stated:** for the project's writing, in the [writing
  standard](../standards/writing.md#cooperative-language); for numbers on the
  site, in [decision 0023](0023-numbers-on-the-public-site.md); and in the
  methodology, by one sentence and a link in Open Inquiry's README, to be
  added in the sweep (STATUS, Next item 5). Nothing else restates it.
- **What changes:** the project's own writing from now on, and its current
  READMEs, status notes, documentation, pages and our own code comments.
  Contest framing (beating, leading, winning, rivals, defeating, dominating,
  arenas, battles, pitting one thing against another) becomes a plain
  description of what was done and found.
- **What stays:**
  - **Words that are the precise technical term** and mean something else:
    a musical beat or a note's attack, an attacker or attack in a security
    threat model, and similar. Where a reader could misread one, the
    document says what it means, once, in plain words.
  - **Verbatim records, quotations and collaborators' preserved originals,
    including their code,** stay as written, as the writing standard already
    asks. The policy documents say so once; individual records carry no
    notes about this policy.
  - **Accepted decision records, past commits and past pull requests** stay
    as they are, since none of them is edited after the fact.
  - **Proper names,** such as the name of a competition or a dataset.
  - **Competitions the project took part in** are described as taking part,
    with their published results stated plainly in the project files. On the
    public site, [decision 0023](0023-numbers-on-the-public-site.md) decides
    which numbers, if any, appear.
- **No disclaimers about this policy** means no notes explaining what we are
  not doing. It doesn't remove provenance, credit or the labels that say an
  AI wrote something, which other rules require.
- **Accountability:** a check will flag contest words in new writing, with
  the technical terms allowed (STATUS, Next item 5). The monthly lessons
  fold-in ([P10](../protocols/P10-lessons.md)) reviews how the standard is
  being followed, and any slip is recorded as a lesson.

## Options considered

- **A short reader's note on each public edition of a verbatim record or
  preserved original,** part of the lead's proposal. Not chosen: the founder asked for the policy to be stated
  once and followed, without disclaimers everywhere.
- **Editing verbatim records to remove adversarial words.** Not chosen: the
  records' value is that they are exactly what was said, and editing them
  would break their checks.

## Consequences

- The project's own writing in every public repository is swept, the most
  visible first, each repository through a reviewed pull request.
- New writing is held to it from now on, by review, and by the check once it
  exists.
- A correction to any reading above needs a new record that supersedes this
  one, because accepted records aren't edited.

## Dissent

None recorded.
