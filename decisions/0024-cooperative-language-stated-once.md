# 0024. Cooperative language, stated once

- **Status:** accepted
- **Date:** 2026-12-21
- **Decided by:** founder and director, Jason
- **Recorded by:** Claude, technical lead

## Context

While deciding which numbers may appear on the public site
([decision 0023](0023-numbers-on-the-public-site.md)), the founder said the
project's purpose is "to demonstrate a different way of doing things, one
based on collaboration and cooperation as the fundamental principles of
organization". In the same message, on 2026-12-21, he went on:

> Sooner should actively remove all language from our project records that
> could be interpreted as adversarial. Even if never intended as such, we are
> moving into the light of public scrutiny where your intention behind your
> words may never be known, but your words remain. We should be aware of how
> our language, all of it, could come across. I know we already do this, and
> take it seriously, but a public launch changes the ballgame, so let's be
> careful to consider these things and look over all language of the project
> that is public.

The technical lead counted the competitive and adversarial words in the 15
public repositories. Most of them are technical terms with another meaning
(a musical beat, a note's attack, an attacker in a security threat model) or
sit in verbatim records and preserved original releases. The lead proposed
keeping those records word for word, sweeping the project's own writing, and
adding a check. The founder replied:

> Sounds good. But we don't have to keep reminding that we are not competing,
> only comparing. We can state it once in the methodology and then follow it
> with our words and actions, thereby negating the need to explain what we are
> not doing. We don't need disclaimers everywhere. We can state our policy in
> the policy documents and follow that policy, and we should always be holding
> ourselves accountable to the very standards we claim to uphold. Those should
> be what we hold ourselves most strictly to, as they will be what others hold
> us to.

## Decision

1. **Public language is cooperative.** Language in the project's public
   writing that could be interpreted as adversarial is removed, whatever was
   intended by it.
2. **The policy is stated once, and followed.** It is stated in the policy
   documents and the methodology. Other documents follow it in their words
   and actions, without disclaimers explaining what we are not doing.
3. **We hold ourselves most strictly to the standards we claim**, because
   they are what others will hold us to.

## How the technical lead applies it

These readings are the technical lead's, put to the founder as an open
question in [STATUS.md](../STATUS.md#open-questions). He may correct any of
them, through a new record that supersedes this one.

- **Where it is stated:** in the [writing standard](../standards/writing.md#cooperative-language)
  for the project's writing, and in [decision 0023](0023-numbers-on-the-public-site.md)
  for numbers on the site. Open Inquiry's method page links to them. Nothing
  else restates it.
- **What changes:** the project's own writing: READMEs, status notes,
  documentation, pages, pull requests, commit messages and code comments.
  Contest framing (beating, winning, rivals, defeating, dominating, arenas,
  battles, pitting one thing against another) becomes a plain description of
  what was done and found.
- **What stays:**
  - **Words that are the precise technical term** and mean something else:
    a musical beat or a note's attack, an attacker or attack in a security
    threat model, and similar. Where a reader could misread one, the
    document says what it means, once, in plain words.
  - **Verbatim records, quotations and collaborators' preserved originals**
    stay as written, as the writing standard already asks. The policy
    documents say so once; individual records carry no notes.
  - **Competitions the project took part in** are described as taking part,
    with their published results stated plainly.
- **Accountability:** a check flags contest words in new writing, with the
  technical terms allowed. The monthly lessons fold-in
  ([P10](../protocols/P10-lessons.md)) reviews how the standard is being
  followed, and any slip is recorded as a lesson.

## Options considered

- **A note on every document or record** saying the project compares and
  doesn't compete. Not chosen: the founder asked for the policy to be stated
  once and followed.
- **Editing verbatim records to remove adversarial words.** Not chosen: the
  records' value is that they are exactly what was said, and editing them
  would break their checks.

## Consequences

- The project's own writing in every public repository is swept, the most
  visible first, each repository through a reviewed pull request.
- New writing is held to it from now on, by the check and by review.
- A correction to any reading above needs a new record that supersedes this
  one, because accepted records aren't edited.

## Dissent

None recorded.
