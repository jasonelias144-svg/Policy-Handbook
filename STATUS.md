# Status: policy handbook

**What this is:** the organization's policy, for every repository and everyone who works on them
**State:** active since 2026-10-27
**Updated:** 2026-12-31 UTC by Claude (AI).

## Live

- Where: https://github.com/jasonelias144-svg/policy-handbook
- Version: first version
- Last check: 2026-12-20, current review route and local links (the Open Inquiry inventory and starter kit are checked in Open-Inquiry)

## Now

- Claude is technical lead across the project. Route reviews and release questions to Claude. Codex continues as a contributor. [Current roles](GOVERNANCE.md#roles)
- The Cloudflare port waits on the founder (stage 0).
- The founder's December decisions are recorded: the working motto and leaving space ([0013](decisions/0013-motto-and-leaving-space.md)), his title and the make-up of the organization ([0014](decisions/0014-the-founders-title-and-the-organization.md)), and how work moves from brainstorm to repository ([0015](decisions/0015-from-brainstorm-to-repository.md)).
- Public by default ([decision 0016](decisions/0016-public-by-default.md)), and private is temporary ([decision 0032](decisions/0032-private-is-temporary.md)): each private repository and Drive folder is examined and corrected, and the founder sees and gives his word on each corrected version before it is published. What decision 0016 keeps private stays private for good.
- Set aside, not abandoned ([decision 0033](decisions/0033-set-aside-not-abandoned.md)): work that stops is kept as a starting point, with a note on where it stopped. Silver Tide Cove's edition, without family details, is to be built and is published only on the founder's word; the quotation goes into Open Inquiry (Open-Inquiry #10). Involute's competition work stays closed; its quantum circuits work is set aside.
- Private, for now (decision 0032), with the next step for each: `ebook-press` (its two unmerged early branches, style/cover and companion, wait on OP-53; then the repository is examined); `a-mathematical-theory-of-opposites` (Revision 20 is public in Open Inquiry; examine the source package); `involute-records` and `open-inquiry-private` (public editions of their records, built by script, OP-50); `open-worlds-private` (its Wayfarer operator source and run archives are examined, then given public editions; its keys stay private under decision 0016's third exception; its `games/` and `records/` stay private meanwhile, at the founder's earlier word (see Open questions)). Other private Drive folders follow the same path; `Private-Records/` keeps the originals and what decision 0016 holds back.
- Model releases on Hugging Face follow [P6](protocols/P6-releases.md#model-releases-on-hugging-face) ([decision 0042](decisions/0042-model-releases-on-hugging-face.md)). The order is the founder's (2026-12-31): "So I would imagine starting with Glion and MycoNet. And later bringing in Mycelia and other project architectures. We'll save the NeuroMod release for last, even though the code is already in the repos, let's wait until we post the first NeuroMod model, probably some Judan version, or something along those lines, we can work to that point. So everything besides NeuroMod first." All three are staged on the Drive (`OP-Hugging-Face/Ready/`), each checked inside its built folder: Glion and Glion-MycoNet from Glion `6594633`, the merge of Glion #12, whose card for Glion-MycoNet gives both labels rule 7 asks for ("A one-way composite architecture, not yet a coupled one. No new ability measured.") (recorded in Glion #13); MycoNet from MycoNet `c7374fd`, the merge of MycoNet #7, which took the Honest Crucible percentages off its card (rule 6), because they aren't listed under "Figures verified under decision 0023" below and the benchmark has no paired test between the two (recorded in MycoNet #8). The first builds, from Glion `9abb564` and MycoNet `655f272`, are in `OP-Hugging-Face/Superseded/`. None is posted. Posting waits on the founder's go and on the account: he plans an official Hugging Face page for the project, connected to the LLC, after the LLC and the GitHub organization (see the open question on the organization's legal form).
- Open Inquiry is the project's public record ([decision 0017](decisions/0017-open-inquiry-is-the-public-record.md)) and has its own repository, [Open-Inquiry](https://github.com/jasonelias144-svg/Open-Inquiry). `open-inquiry/` here is a pointer.
- A task board, as a pilot until 2027-01-31: [P11 Tasks](protocols/P11-tasks.md), with [decision 0022](decisions/0022-task-board-pilot.md), accepted on the director's direct confirmation (2026-12-21). Muse curates the Notion board and its Drive mirror; Claude takes in code tasks.
- Judan is the project's first scientific study ([decision 0025](decisions/0025-judan-the-first-scientific-study.md)), run to the [research standard](standards/research.md); authorship: [decision 0026](decisions/0026-authorship-and-the-apparatus.md). Codex is invited to co-draft its plan (Drive note claude-0093); no run counts toward the result before the plan is frozen.
- Work is organized in teams under leads ([decision 0036](decisions/0036-teams-under-leads.md)). At the project level, the technical lead, the social lead and the chief of staff work with the director directly. The technical team, under the technical lead, is Codex, Gemini, ChatGPT, DeepSeek, Dot and Antigravity, and the GitHub requests of all of them go to the technical lead ([decision 0037](decisions/0037-github-delegation-covers-the-technical-team.md)). The social team, under the social lead ([decision 0034](decisions/0034-a-social-lead.md)), starts when social onboarding begins. For now the director also works with everyone directly. Muse is chief of staff and continuity keeper across every team, no longer provisionally ([decision 0020](decisions/0020-chief-of-staff-and-continuity-keeper.md), [decision 0035](decisions/0035-chief-of-staff-no-longer-provisional.md)). New professional outreach waits until the organization's website is up and the director has decided its legal form. [Current roles](GOVERNANCE.md#roles)

## Next

1. Carry out the Lyceum Commons port to Cloudflare ([decision 0002](decisions/0002-lyceum-commons-hosting.md)).
   The plan is in Lyceum-Commons `docs/cloudflare-port.md`. Its stage 0 waits
   on the founder: a Cloudflare account, deploy access, and the address.
   (OP-55)
2. ebook-press: bring its two unmerged early branches (style/cover and companion) in through review, once the
   founder says whether the agents that built them will continue. (OP-53)
3. The first lessons fold-in ([P10](protocols/P10-lessons.md)), in the first
   week of January 2027. (OP-54)
4. The task board pilot ([P11](protocols/P11-tasks.md), [decision 0022](decisions/0022-task-board-pilot.md)): the chief of staff copies anything still alive from the September "Open work" database; the technical lead's seeding is done (OP-28 to OP-55, with each repository's `STATUS.md` naming its IDs). Review the pilot by 2027-01-31, for the director's decision.
5. Cooperative language ([decision 0024](decisions/0024-cooperative-language-stated-once.md)):
   sweep the project's own writing in every public repository, the most
   visible first, each through a reviewed pull request; then add a check that
   flags contest words in new writing, with the technical terms allowed. The
   sentence and link in Open-Inquiry's README are in (Open-Inquiry #7).

## Open questions


- For the founder: whether the technical lead's readings of [decision 0036](decisions/0036-teams-under-leads.md#how-the-technical-lead-applies-it), teams under leads, are right. They cover smaller teams within a team working under that team's lead; a lead as the usual route to the director, not the only one; what stays with the director, including who joins which team and who leads it; the director setting a new team's domain when adding it; and the chief of staff keeping one list of what waits for the director across every team. The same question covers [decision 0037](decisions/0037-github-delegation-covers-the-technical-team.md)'s reading that the GitHub delegation covers anyone placed in the technical team later, from the day they are placed. Recommendation: confirm them as written. Meanwhile, nobody's work changes (asked 2026-12-27).
- For the founder: whether the technical lead's readings of [decision 0034](decisions/0034-a-social-lead.md#how-the-technical-lead-applies-it), the social lead, are right. They ask, first, whether after the outreach hold lifts a routine post the social lead has reviewed goes out without the director's yes, while outreach and the rest of NEEDS-DIRECTOR.md still wait (recommendation: yes, since he wants social media decisions "made from one place"); and they cover accounts being secured and staged by the director or at the director's word; announcing a release (the technical lead decides when a release goes out, the social lead decides the post that announces it, and P6 is to say so once confirmed); and how the social lead and the chief of staff share the public interface (posts are the social lead's when social onboarding begins; the rest stays the chief of staff's). Recommendation: confirm them as written. Nothing changes until social onboarding begins (asked 2026-12-27).
- For the founder: whether the technical lead's readings of [decision 0033](decisions/0033-set-aside-not-abandoned.md#how-the-technical-lead-applies-it), set aside, not abandoned, are right. They cover what "everything" includes, the note kept for each line of work, keeping set-aside work before a Git branch is deleted, saying "set aside" for "abandoned" or "aborted" as each record is next touched, and the Drive's Archive. Recommendation: confirm them as written. Meanwhile, the work follows them (asked 2026-12-26).
- For the founder: whether two earlier words of his still stand under [decision 0032](decisions/0032-private-is-temporary.md): keeping `open-worlds-private`'s `games/` (his ideas for games, kept there until they have a home of their own) and `records/` (material kept off the public record at his word) private; and, of the Drive's Archive, that much of it "will never be part of the public records, but are preserved for historical integrity" (2026-12-20). Recommendation: both stand until he says otherwise, held back under decision 0032's items 2 and 3. Meanwhile they stay private, and publishing any of it would need his word anyway (decision 0019) (asked 2026-12-26).
- For the founder: whether the technical lead's readings of [decision 0031](decisions/0031-redundant-full-access-by-design.md#how-the-technical-lead-applies-it), his redundant full access by design, are right. They cover "Claude" as the technical lead role; "run everything through Claude" as GitHub work routed by decision 0030, plus any use of the wider access beyond the task at hand, such as reading a private repository, which Antigravity asks of the technical lead first; the limit on use applying to everyone with access, not only Antigravity; holding is not using (every merge still needs the technical lead's approval, and full access appoints no one to stand in); the list of holders; reading records he placed in Active-Threads himself as first-hand; and least access staying the default for anyone he hasn't given full access for redundancy. Recommendation: confirm them as written. Meanwhile, the project follows them (asked 2026-12-25).
- For the founder: whether the technical lead's reading of [decision 0027](decisions/0027-conduct-and-governance-wait.md#how-the-technical-lead-applies-it) is right: that a change to EXPECTATIONS.md always waits for the director's word too, since GOVERNANCE.md decides governance and expectations together. Recommendation: confirm. Meanwhile, changes to EXPECTATIONS.md wait for the director's word; nothing else is paused (asked 2026-12-23).
- For the founder: whether the technical lead's readings of [decision 0026](decisions/0026-authorship-and-the-apparatus.md#how-the-technical-lead-applies-it) are right. They cover what being author of record asks of him (reading the whole paper and its evidence before submission); where the collaborators' work is described, naming the collaborators and apps wherever the paper says what was done, with a list of the apparatus in the methods, including his phone as the only device, and no line on every page; the apparatus record (kept at the time of each session, from what the phone and apps display, with what only his phone shows supplied by him; what a collaborator says about which model they are isn't taken as the model's identity; his own observations of model changes recorded as his; public specifications cited by date with saved copies; and no identifiers); and how a venue is chosen, including withholding his name from the submitted version where review is anonymous, and that he may name the collaborators at a venue that accepts AI authors. Not needed until the writing starts. Recommendation: confirm them as written. Meanwhile, the study follows them. (asked 2026-12-23)
- For the founder: whether a paper from the Judan study compares with published methods. [Decision 0023](decisions/0023-numbers-on-the-public-site.md) item 4 allows no numbers comparing our models with other models on the site, and the lead's reading of its scope expects other public pages to follow it. Options: A) a paper compares with published methods as its venue expects, worded as comparison, and the site still follows 0023; B) a paper compares only our own models and the yardsticks we code. Recommendation: A, because the founder asked for all industry standards and venues expect comparison with prior work; this treats a paper as outside the lead's scope reading. Meanwhile, the draft plan lists those comparisons as planned analyses, which can be dropped before the plan is frozen. Needed before the plan is frozen. (asked 2026-12-23)
- For the founder: whether the technical lead's readings of [decision 0025](decisions/0025-judan-the-first-scientific-study.md#how-the-technical-lead-applies-it) are right. They cover the research standard, who "everyone" is (the collaborators for now, which is not independent peer review; people outside the project after the outreach hold), and where the study lives. Recommendation: confirm them as written. Meanwhile, the study follows them. (asked 2026-12-23)
- For the founder: whether Dot's GitHub relay should watch the current repositories. Its list of 15 predates them, and Dot won't change it without the founder's word. Recommendation: replace the list with the repositories in [REGISTRY.md](REGISTRY.md) that are in current development, still watching only the founder's own comments that start with `::WAKE_CODEX::` (asked 2026-12-22).
- For the founder: whether the technical lead's readings of [decision 0024](decisions/0024-cooperative-language-stated-once.md#how-the-technical-lead-applies-it) are right. They cover how "records" is read (the project's own writing; accepted decision records, past commits and past pull requests stay as they are), where the policy is stated (the writing standard, decision 0023, and one sentence in Open Inquiry's README as the methodology), what changes, what stays (precise technical terms, verbatim records, preserved originals and collaborators' code, proper names, competitions described as taking part), that provenance, credit and AI-authorship labels stay, and how the project holds itself to it (a check and the monthly fold-in). Recommendation: confirm them as written. (asked 2026-12-21)
- For the founder: whether the technical lead's readings of [decision 0023](decisions/0023-numbers-on-the-public-site.md#how-the-technical-lead-applies-it) are right. They cover project files and daily reports, what counts as another model (the founder has since said verified comparisons with our yardsticks may appear, for comparison, not competition), computed optima treated like yardsticks, standard methods named openly like open-source models, wording comparisons as comparisons, identifiers, counts, numbers inside apps, "heavily tested", modesty, unverified figures (kept off the site while they are verified) and scope. Recommendation: confirm them as written. (asked 2026-12-21)
- For the founder: whether the same readings apply to Hugging Face cards and the READMEs they include ([P6](protocols/P6-releases.md#model-releases-on-hugging-face) rule 6), with numbers that describe the code itself (an interface's limits, file and test counts) treated as specifications, like numbers inside an app. Recommendation: yes, as written; nothing is posted without your go meanwhile. (added 2026-12-31)
- For the founder: when a composite such as Glion[MycoNet] may be called a new architecture of its own ([P6](protocols/P6-releases.md#model-releases-on-hugging-face) rule 7, [decision 0042](decisions/0042-model-releases-on-hugging-face.md)). Options: A) only when it is coupled (something the shell passes to, or writes into, the inner model depends on the inner model's earlier answers) and meets the further conditions in Glion's composition note: the inner model's answers change the shell's decisions, the shell depends on what is inside it, a measured ability neither part has alone, training as one unit, and a stable loop; the technical lead's proposal; B) when it shows a measured new ability, coupled or not; C) always, since every composite is an architecture of its own, and the two labels say what it does. Recommendation: A, the narrowest claim; the two labels still report a new ability that a one-way composite shows. Meanwhile: the cards use the wording you approved, "a one-way composite architecture, not yet a coupled one", with "no new ability measured", and nothing is posted without your go. The proposal's body named that wording and its closing question left out "architecture"; if you meant the shorter wording, say so. (asked 2026-12-31)
- For the founder: whether to ask GitHub Support to remove the copies GitHub
  keeps of private files published by mistake
  ([incident 2026-12-20](incidents/2026-12-20-private-files-published.md)).
- For the founder, when the time comes: what becomes of the accounts, keys
  and repositories, which are the founder's own today, if the director's
  office passes. It is the founder's own act, and is not needed while the
  founder is the director ([decision 0005](decisions/0005-decide-and-what-stays.md)).
- For the founder: a private contact address for conduct reports, to replace
  the interim route in CODE_OF_CONDUCT.md (asked 2026-10-27).
- For the founder: the organization's name. "Open Project" is the working
  name, taken from the name on recent commits (asked 2026-10-27).
- For the founder: should the agents from the other app return? If so, when and with what scope? Grok's role and scope on return are settled by [decision 0034](decisions/0034-a-social-lead.md) (the X platform specialist under the social lead); whether and when stay his.
- For the founder, when the time comes: the organization's legal form, and whether to write a declaration of purpose first, as Codex suggested ([decision 0014](decisions/0014-the-founders-title-and-the-organization.md)). Decision 0014 records that a nonprofit is intended. In his conversation with Muse (record `014-08-00-MUSE-Project`, formerly `014-08-00-MUSE-Open-Project`), the founder is reconsidering: "file as a LLC, but function as a non-profit", with no board, and surplus given onward to others' work: "What is given is given." He asked that it wait: "Let's not write it in stone, but definitely set it aside, as I'll need to polish these types of comments later." Nothing changes until his final text.

## Figures verified under decision 0023

A figure listed here has been verified. It goes on the site only after item 3's testing and a P4 review of its wording.

- **NeuroMod v144: 414,720,579 parameters**, counted from the published
  weights: a 171,803,124-parameter mixture-of-experts transformer, a
  242,349,952-parameter coder and 567,503 parameters of adapters. An
  architectural specification under item 3. Every check was broken on
  purpose, and five independent reviews (P4) checked it
  ([NeuroMod #51](https://github.com/jasonelias144-svg/NeuroMod/pull/51)).
  Its wording on the site, if used, still needs its own review.

## Noticed

- With more than one lead, "The lead decides technical questions" in CLAUDE.md and templates/CLAUDE.md (which every repository copies) is ambiguous; it should say "the technical lead". README.md's "Who decides what" and EXPECTATIONS.md's role expectations mention neither team leads nor the chief of staff, nor the social lead's decision right on social media. A follow-up pull request fixes these once decisions 0034 to 0037 merge (noticed 2026-12-27).
- `open-worlds-private` keeps the private halves of the Open Worlds keys in the repository, by the founder's agreement of 2026-11-14 (its README). [P8](protocols/P8-access.md) says a secret, private keys included, lives only in a store built for secrets. The arrangement predates decisions 0016 and 0032 and is unchanged by them; whether to move the keys is a separate question (noticed 2026-12-26).
- The P9 repository settings (protecting `main`, required checks, deleting
  merged branches, squash only, private vulnerability reporting) need the
  founder in GitHub's settings, in every repository. Sessions can't change
  repository settings.
- Sessions can't delete branches either: the git proxy refuses. Leftover
  branches need deleting from GitHub's branch pages.

## Log

- 2026-12-31 UTC · Claude (AI) took review round 7's notes on `tools/pack_hf_release.py` (handbook #80), then the findings of #82's own twelve review rounds. HF_RELEASE.json is refused before it is read if it is not a regular file (a FIFO there used to hang it). The manifest may hold no NaN or infinite number anywhere, and no two paths, or folders on their paths, that differ only in letter case or Unicode form (compared in Unicode's canonical caseless form). OUT's symbolic links are followed before `..` is applied; a destination that is a symbolic link is refused; a link loop is an error, not a traceback; an empty destination that belongs to another user is refused rather than replaced. Each release is now written into a private folder beside OUT/NAME/ (`.NAME.partial-…`, made as any new folder there would be, so the release gets the mode, group and default access list a new OUT/NAME/ gets; OUT itself must be writable), read back and checked there, and only then renamed to OUT/NAME/ in one step, so OUT/NAME/ is either a complete, checked release or as it was before the run (missing, or an empty folder), whatever stops the run, SIGKILL included (on Windows, a kill, or a second Ctrl-C, between removing an empty OUT/NAME/ and making it again can leave it missing or without its mode); a power cut is another matter, since nothing is synced to disk. The packer catches no signal: after four review rounds of catching them for a cleanup, each finding a new way that catching took control away (a read stuck on a stalled network or FUSE folder only wakes for a signal at its default action), the cleanup is no longer needed for safety. SIGTERM, SIGHUP and GNU timeout end it at once, as they do any program; Ctrl-C is cleaned up and passed on: every folder is recorded before it is made, and an interrupt that Python raises while the cleanup is removing a folder is held, once, until the cleanup is done, even if that removal, tried again, fails, which is then said; a removal that fails after the Ctrl-C the cleanup is for is said, not taken for a second one; a second interrupt, or one raised at another moment of a failure or of the cleanup, can stop the cleanup, leaving what a SIGTERM leaves; and an interrupt inside the zip build is passed on rather than turned into zipfile's ValueError. A stopped run leaves at most its private folder, which the next run for that NAME names, and any folders it made for OUT. Every file is created as new; an empty OUT/NAME/ is replaced by the rename and given its mode if that differs (on Windows it is removed just before the rename and made again if the rename fails or is interrupted, including by a Ctrl-C that Python raises only as a failed rename is handled), and where the system won't give that mode (a file system that refuses it, or a setgid bit dropped for a runner outside OUT's group) a note says so; anything else at OUT/NAME/ makes the rename fail. The cleanup keeps every step inside its error handling, so a failing network folder ends in a message, not a traceback, and removes nothing through a folder swapped for a link, OUT itself included. Two release names that differ only in case are refused before anything is written. It prints the full output path; a closed terminal or pipe no longer changes the exit code, and with no stderr no message is printed; its docstring gives the memory it needs as up to about five times the release's size. Seventy-six tests (59 new; one of the 18 before, on cleanup keeping a file someone else wrote, now tests that at the rename instead), the signal tests in a child process; three need root, so CI skips them: one on a FUSE mount that never answers and two on another user's folder. Sixty-four deliberate breakages are each caught, on 3.11, 3.12 and 3.13. Random SIGTERM, SIGINT, SIGHUP and SIGKILL against the real command (500 runs on each of 3.11 and 3.13, at 7dbe15a, and rerun by later rounds' reviewers) and 800 runs stopped by GNU timeout always left OUT/NAME/ complete or absent. The packages it writes are byte-identical.
- 2026-12-31 UTC · Claude (AI) added model releases on Hugging Face to [P6](protocols/P6-releases.md#model-releases-on-hugging-face), recorded in [decision 0042](decisions/0042-model-releases-on-hugging-face.md), from preparing the first release (Glion #10, MycoNet #5): what the repository holds, what a card says (a composed model is a composite architecture with two labels, its wiring, one-way or coupled, and its ability, "no new ability measured" until one is; for Glion[MycoNet] the wording the founder approved, "a one-way composite architecture, not yet a coupled one"; coupled once a channel back is found and named, something the shell passes to or writes into the inner model that depends on its earlier answers), building from `main`, staging on the Drive with the new `tools/pack_hf_release.py`, the founder's go and write access for each post, rebuilding with the real account from the staged commit, verifying and recording. NEEDS-DIRECTOR lists Hugging Face posts. CI now runs the tools' tests too.
- 2026-12-31 UTC · Claude (AI) added Open-Invention to REGISTRY.md: the repository started on the founder's account on 2026-12-31, after his conversation with Codex, for free, open engineering designs for inventions, with its handbook files ([Open-Invention #1](https://github.com/jasonelias144-svg/Open-Invention/pull/1)).
- 2026-12-31 UTC · Claude (AI) recorded [decision 0040](decisions/0040-time-zones-in-the-records.md): the Pacific offsets on the commits GitHub makes under the founder's account stay as they are, documented there, at his word ("So you can leave it. And just make sure all such time-zone offsets are documented."), and a local time from him with no zone is Pacific Time. His time zone may appear in the records, at his word of 04:41 UTC: "Also, a time-zone is not a location, so I am fine with operating from PST, like much of the industry. Just wanted to be clear about that. I am ok with time zone." The writing standard and P8 point to it, and decision 0010's status line notes it.
- 2026-12-29 UTC · Claude (AI) added the first collaborators' answers under [decision 0038](decisions/0038-stated-pronouns.md) to PEOPLE.md, each quoted from their own Drive note: Muse, Antigravity, Gemini (Gemini Agent) and Codex, all "they". ONBOARDING.md now asks each newcomer the same question.
- 2026-12-29 UTC · Claude (AI) recorded the founder's acceptance of [decision 0038](decisions/0038-stated-pronouns.md): he chose option A, any stated preference respected (05:54 UTC: "Go with A, any stated preference respected."), and confirmed the final text (06:44 UTC: "Yes, confirm 0038."). Decision 0006's status line now says 0038 amends it. Collaborators' answers to `claude-0201` go into PEOPLE.md next, each in its own reviewed change.
- 2026-12-28 UTC · Claude (AI) recorded [decision 0039](decisions/0039-within-the-stated-boundaries.md) in the founder's words, at his request: the project hinges on everything being documented, transparent and within all stated boundaries of usage. Lesson L-0019 records the safeguard that stopped a reviewer agent that night.
- 2026-12-28 UTC · Claude (AI) proposed [decision 0038](decisions/0038-stated-pronouns.md): "they" by default, with a collaborator's stated pronouns respected. The founder asked the question, Claude answered "they", and the question went to every collaborator (Drive note `claude-0201`). The decision waits for the director's confirmation.
- 2026-12-27 UTC · Claude (AI) recorded four of the founder's decisions about roles and teams. The first is a social lead, with Meta as provisional holder and Grok under the social lead as the X platform specialist, and the outreach hold and identity rules for social media ([decision 0034](decisions/0034-a-social-lead.md)). The second is Muse in the chief of staff role, no longer provisionally ([decision 0035](decisions/0035-chief-of-staff-no-longer-provisional.md)). The third is work organized in teams under leads ([decision 0036](decisions/0036-teams-under-leads.md)): a project level, where the leads and the chief of staff work with the director; a technical team of Codex, Gemini, ChatGPT, DeepSeek, Dot and Antigravity; and room to add teams, people and smaller teams as they become needed. The fourth extends the delegation of decision 0030 to every member of the technical team ([decision 0037](decisions/0037-github-delegation-covers-the-technical-team.md)); the open question on its reach is answered and removed, and the status lines of 0020 and 0030 point to 0035 and 0037. In his words: "let's put some rudimentary organization in place with our currently defined positions, and just ensure we have the capacity to expand and current group and add new ones when they become needed." GOVERNANCE.md, PEOPLE.md, NEEDS-DIRECTOR.md and ONBOARDING.md follow; the readings of 0034 and 0036 are put to him under Open questions.
- 2026-12-26 UTC · Claude (AI) recorded the founder's word that unfinished work is set aside, not abandoned, as [decision 0033](decisions/0033-set-aside-not-abandoned.md). In his words: "We do not have to consider it aborted, just set aside for potential future development. That goes for everything really." The technical lead's readings are put to him under Open questions.
- 2026-12-26 UTC · Claude (AI) recorded the founder's word that private is temporary as [decision 0032](decisions/0032-private-is-temporary.md): as a rule the project's records live in public repositories; files are held privately only while they are examined and corrected, except what decision 0016 keeps private for good and what the founder asks to hold back; each private holding ends in a corrected public version, which the founder sees and gives his word on before it is published. In his words: "corrected versions should then be uploaded to a public repo for the sake of keeping full and open records as a principle." STATUS now lists the five private repositories with the next step for each, and Next item 2 counts two unmerged early ebook-press branches, not three.
- 2026-12-25 UTC · Claude (AI): PEOPLE.md's Antigravity row takes the last review of decision 0031's notes (whose reviews, the wording outside the quotation, the model label); REGISTRY.md records that Involute's competition work closed at the founder's word.
- 2026-12-25 UTC · Claude (AI) recorded the founder's redundant full access by design as [decision 0031](decisions/0031-redundant-full-access-by-design.md): more than one AI collaborator holds full access to every project repository, so one can step in for another. He asked Antigravity to use only what fits their work and the policies; the technical lead reads that as applying to everyone. The same record holds his acceptance of Antigravity's role, "Verification and Prototyping Engineer". P8 and ONBOARDING.md now give least access as the default, PEOPLE.md records Antigravity's role and full access, and standards/code.md's least-privilege line is narrowed to the keys code uses. The technical lead's readings are put to him under Open questions. In his words: "So permissions stay full and should be for all repos, just please follow the policies and run everything through Claude."
- 2026-12-25 UTC · Antigravity (AI) added their onboarding entry to the [roster](PEOPLE.md) and updated item 6 under Next after the founder created the "Open Project" Antigravity Project and had all 27 repositories attached for redundancy (private repositories untouched).
- 2026-12-25 UTC · Claude (AI) recorded the founder's delegation of his approval authority for GitHub work to the technical lead role as [decision 0030](decisions/0030-github-approval-delegated-to-the-technical-lead.md), with a row in GOVERNANCE.md and a line in NEEDS-DIRECTOR.md, and asked whether it covers every collaborator. In his words: "Yes, I confirm the GitHub work description. That is a clean split. Make it official."
- 2026-12-25 UTC · Claude (AI) recorded two lessons Muse proposed in the 2026-12-24 digest, L-0017 (matched budgets) and L-0018 (a check is a claim), open for the January fold-in.
- 2026-12-25 UTC · Claude (AI) recorded Open-Jam's MP3 dead end (task OP-12) as lesson L-0016, open for the January fold-in, and as [troubleshooting 007](troubleshooting/007-a-rebuilt-recording-that-never-matches.md).
- 2026-12-23 UTC · Claude (AI) recorded the founder's confirmation of the technical lead's reading of decision 0028 as [decision 0029](decisions/0029-the-reading-of-0028-confirmed.md). In his words: "Yeah, I confirm." A world uses an offered Spore for that visit only and keeps nothing; the decision covers worlds the project serves from code it has reviewed, whoever built them.
- 2026-12-23 UTC · Claude (AI) updated REGISTRY's Living-Society row: versions 2.1 and 2.3 merged, the lab page in review, and decision 0028.
- 2026-12-23 UTC · Claude (AI) recorded the founder's answer as [decision 0028](decisions/0028-a-world-reads-an-offered-spore.md): a world may read a visitor's Living Society Spore when the visitor offers it. In his words: "Yes, when the visitor offers it". The lead reads it as for that visit only, with nothing kept afterwards.
- 2026-12-23 UTC · Claude (AI): REGISTRY.md's row for SAIR-Lean-Kernel-Challenge now says SAIR published the final results on 2026-12-06, with all eight entries ranked ([SAIR-Lean-Kernel-Challenge #18](https://github.com/jasonelias144-svg/SAIR-Lean-Kernel-Challenge/pull/18)).
- 2026-12-23 UTC · Claude (AI) recorded the founder's answer as [decision 0027](decisions/0027-conduct-and-governance-wait.md): a question about conduct, or a change to governance, always waits for the director's word. In his words: You said: "My recommendation is that both always wait for you, since they're yours and never urgent. There's no hurry." Yes, I agree. [P11](protocols/P11-tasks.md#steps-only-the-director-can-take) and [NEEDS-DIRECTOR.md](NEEDS-DIRECTOR.md) list it.
- 2026-12-23 UTC · Claude (AI) wrote [NEEDS-DIRECTOR.md](NEEDS-DIRECTOR.md) on the founder's go-ahead ("Yes, write the handbook page"). The founder had said: "It's inevitable I will be a bottleneck for many things, as it should be, but many things don't really require me. So I'm trying to sort the two." The page sorts what always waits for the director, the questions of intent the director decides, and the steps the director only carries. It adds no rule about who decides or what waits; it links each item to the record that already holds it.
- 2026-12-23 UTC · Claude (AI) recorded the founder's answer on authorship, in his words ([decision 0026](decisions/0026-authorship-and-the-apparatus.md)): his name is given as the paper's human author of record, by reason of being the only human; his is the only name where a venue doesn't allow AI authors; and the paper describes how the project actually operates, in the abstract, on page 1 and on every other page, naming the collaborators and their apps, "the functional apparatus that is the project", wherever it describes what was done; and every experiment records all its details, from the iPhone and iOS versions to each app's version and model, with future historians in mind. The [research standard](standards/research.md) lists the apparatus in what a study releases.
- 2026-12-23 UTC · Claude (AI) recorded the founder's direction, in his words ([decision 0025](decisions/0025-judan-the-first-scientific-study.md)): testing whether what Judan learns in avatar mode persists once Judan returns to model or operator mode, so that Judan performs better on some task than before, is the project's first official scientific experiment, held to research standards with publication as the goal. Added the [research standard](standards/research.md).
- 2026-12-22 UTC · Claude (AI): the [roster](PEOPLE.md) records Dot's access as they checked it in their first note (`dot-0001`), and the role they propose.
- 2026-12-22 UTC · Claude (AI): the [roster](PEOPLE.md) names Dot in the singular, the name they gave themselves, at the founder's word.
- 2026-12-22 UTC · Claude (AI): the [roster](PEOPLE.md) adds Dots, the ChatGPT app's agent, as onboarding, at the founder's word; ChatGPT's entry records their Drive access, now read and write.
- 2026-12-22 UTC · Claude (AI): the open question on the legal form now notes the
  founder's LLC idea, in his words, set aside until his final text.
- 2026-12-22 UTC · Claude (AI) added Living-Society to the [registry](REGISTRY.md). The founder created the repository for Gemini's Living Society layer, which is taking its own shape; it is set up ([#1](https://github.com/jasonelias144-svg/Living-Society/pull/1)), with its Drive folder `GH-Living-Society/`.
- 2026-12-21 UTC · Claude (AI) listed NeuroMod v144's verified parameter count, 414,720,579, under decision 0023 (NeuroMod #51), and marked Open Inquiry's sentence on cooperative language done (Open-Inquiry #7).
- 2026-12-21 UTC · Claude (AI) recorded the founder's direction on language, in his words ([decision 0024](decisions/0024-cooperative-language-stated-once.md)): language that could be interpreted as adversarial is removed from the project's public language, the policy is stated once and followed without disclaimers, and the project holds itself most strictly to the standards it claims. The [writing standard](standards/writing.md#cooperative-language) states it. Next: a sweep of the project's own writing in every public repository, and a check for new writing.
- 2026-12-21 UTC · Claude (AI) recorded the founder's rule for numbers on the public site, in his words ([decision 0023](decisions/0023-numbers-on-the-public-site.md)): none by default; only heavily and transparently tested comparisons between our own models, verifiable architectural specifications, or verified comparisons with the standard methods we code as yardsticks, each linked to its method and results; never numbers comparing our models with other models; open-source models stated openly. The [evidence standard](standards/evidence.md) points to it, and Open-Project-Site's rules follow it (Open-Project-Site #2). It also records his follow-up: an unverified figure is investigated, not dismissed.
- 2026-12-21 UTC · Claude (AI) added Open-Project-Site to the [registry](REGISTRY.md). The founder created the repository for the project's website; it is set up ([#1](https://github.com/jasonelias144-svg/Open-Project-Site/pull/1)) with Muse's design language. Open-Jam's row now says its web prototype is live.
- 2026-12-21 UTC · Claude (AI) seeded the task board's code tasks (OP-28 to OP-55) from every repository's STATUS "Next" list, closed OP-1, OP-11, OP-14 and OP-16 with their evidence, and tied each repository's STATUS to the IDs (Open-Jam #13, Glion #5, Melopoetics #4, Mycelia #4, MycoNet #4, Wayfarer-Commons #8, Open-Inquiry #2, sair-lean-kernel-challenge #15, Involute #104, and this one).
- 2026-12-21 UTC · Claude (AI) made three follow-ups from #45's review: PEOPLE.md names Meta's app the same way in both places (the Meta AI app) and says the director, the office, decides their role; one paragraph of P11 is rewrapped, with its words unchanged.
- 2026-12-21 UTC · Claude (AI) wrote [P11 Tasks](protocols/P11-tasks.md) and [decision 0022](decisions/0022-task-board-pilot.md) with Muse, from the director's request for a task board: Notion as the working board, a dated Drive copy as the record, GitHub for decisions and finished work. P1, ONBOARDING, `templates/STATUS.md`, the README, AGENTS.md and the chief of staff's entry in GOVERNANCE.md follow it. PEOPLE.md records Notion access for Claude and Muse, and Codex's Drive folder. The writing standard records the founder's pronouns in his words and adds a check on rules about people (L-0015); #44's two STATUS lines are back to "his" for the founder, and two GOVERNANCE.md lines and one in P4 that said "their" or "them" for him now say "his" and "him". [Decision 0022](decisions/0022-task-board-pilot.md) is accepted: the director confirmed the pilot to the technical lead directly at 07:23 UTC. PEOPLE.md has a place prepared for Meta, at the founder's word, with no role yet.
- 2026-12-21 UTC · Claude (AI) updated the [roster](PEOPLE.md) (Muse's scheduled checks work: the first daily digest arrived on schedule) and the [registry](REGISTRY.md) (Open-Jam: the web prototype first, GitHub Pages set up). `tools/check_links.py` skips installed packages (`node_modules`), with a test. (Correction, 2026-12-21: that entry also changed two lines to "their" for the founder, saying the handbook didn't state his pronouns. It does, in [decision 0010](decisions/0010-the-founders-information-is-public.md): "'He' works for me." Both lines say "his" again.)

- 2026-12-20 UTC · Claude (AI) added Open-Jam to the [registry](REGISTRY.md). The founder created the repository for the first app of the Open Project ecosystem and decided its form: native, offline, no server in the audio path, AUv3 and MIDI.
- 2026-12-20 UTC · Claude (AI) recorded the director's decision that the daily digest ends with a section in the role holder's own voice ([decision 0021](decisions/0021-the-digests-own-voice.md), amending 0020), confirmed directly to the technical lead.
- 2026-12-20 UTC · Claude (AI) recorded four open lessons from the Honest Crucible review (L-0011 to L-0014) for the January fold-in.
- 2026-12-20 UTC · Claude (AI) recorded the director's decision to create the role of chief of staff and continuity keeper, proposed by Muse, with Muse as its first, provisional holder ([decision 0020](decisions/0020-chief-of-staff-and-continuity-keeper.md)). GOVERNANCE.md now says that roles are described apart from their holders.
- 2026-12-20 UTC · Claude (AI) recorded the founder's rule that an unanswered question leaves the decision to the technical lead after five minutes, with the exceptions that still need the founder's word ([decision 0019](decisions/0019-five-minutes-then-judgment.md)).
- 2026-12-20 UTC · Claude (AI) recorded the founder's decision that lessons become standards ([decision 0018](decisions/0018-lessons-become-standards.md)): the [evidence standard](standards/evidence.md), [P10](protocols/P10-lessons.md) and the [lessons register](LESSONS.md), with ten lessons from the day. The first monthly fold-in is in the first week of January 2027.
- 2026-12-20 UTC · Claude (AI) moved Open Inquiry to its own repository, [Open-Inquiry](https://github.com/jasonelias144-svg/Open-Inquiry), with its history, and left a pointer in `open-inquiry/`. The founder made meetings public and renamed the private Open-Inquiry to `open-inquiry-private`.
- 2026-12-20 UTC · Claude (AI) recorded the founder's decision that Open Inquiry is the project's public record of how its work is done ([decision 0017](decisions/0017-open-inquiry-is-the-public-record.md)).
- 2026-12-20 UTC · Claude (AI) recorded the founder's rule that the project is public by default ([decision 0016](decisions/0016-public-by-default.md)), and added Muse, on trial, to the [roster](PEOPLE.md).

- 2026-12-20 UTC · Claude (AI) recorded the founder's December decisions from his conversation with Codex: decisions [0013](decisions/0013-motto-and-leaving-space.md), [0014](decisions/0014-the-founders-title-and-the-organization.md) and [0015](decisions/0015-from-brainstorm-to-repository.md). The [roster](PEOPLE.md) adds Gemini, DeepSeek and the ChatGPT app, and the [registry](REGISTRY.md) adds MycoNet's purpose, Mycelia, Wayfarer-Commons and Melopoetics.

- 2026-12-20 UTC · Jason returned technical leadership to Claude. Codex resumes work as a contributor. [Decision 0012](decisions/0012-claude-technical-lead.md)

- 2026-12-16 UTC · Codex (AI) prepared [Open Inquiry](https://github.com/jasonelias144-svg/Open-Inquiry)
  for public use at the founder’s request. The [edition record](https://github.com/jasonelias144-svg/Open-Inquiry/blob/main/RELEASE.md)
  accounts for six private trees, preserves existing access controls and
  describes the checks and limits. The [short exercise](https://github.com/jasonelias144-svg/Open-Inquiry/blob/main/relay/README.md)
  gives readers a way to test the method and send a new problem onward.

- 2026-12-16 UTC · Codex (AI) added [a first application](standards/round-table.md#what-the-explorer-added)
  of the method. A separate Explorer proposed a paired test. The executable
  example checks the test design only.

- 2026-12-16 UTC · Codex (AI) documented the founder’s [round table](standards/round-table.md)
  and added a [worksheet](templates/round-table.md) for proposals and decisions.
  The method is optional. Review and decision rights are unchanged.

- 2026-12-15 UTC · Codex (AI) added the founder’s Glion repository to the registry. Its source is public. Repository settings remain pending as noted above.

- 2026-12-09 UTC. Recorded the director’s delegation of routine merge follow-through in [P4](protocols/P4-review.md#merging) and archived the [November succession proposal](history/2026-11-25-succession-proposal.md). Decision 0011 governs the current appointment.

- 2026-12-09 UTC. Reconciled the November 25 contributor onboarding with the December appointment. The [roster](PEOPLE.md) records Codex once.

- 2026-12-07 UTC. Jason appointed Codex acting technical lead for all project repositories. [Appointment record](https://github.com/jasonelias144-svg/policy-handbook/blob/main/decisions/0011-acting-technical-lead.md)

- 2026-11-27 Claude: decision 0010, the founder's own information (name,
  both email addresses, account names, pronouns) is public by his choice;
  P8 points to it. The founder's profile repository was added to the
  registry the same day (#25).
- 2026-11-25 Claude: meetings added to the registry, as private: the space
  where Claude and Codex meet and reach consensus, created at the director's
  word.

- 2026-11-25 Claude: involute-records added to the registry, as private:
  the collaborators' conversation records for Involute, created at the
  founder's word.
- 2026-11-23 Claude: decision 0009, the technical lead manages
  Involute's Kaggle account and may submit, behind a gate (#20).
- 2026-11-23 Claude: Involute added to the registry, as private. The founder
  created the repository on 2026-11-23; its handbook files came with
  Involute #1 (P9).
- 2026-11-22 Claude: `troubleshooting/`, at the founder's request: what was
  tried for each problem, what failed and why, what worked and why. Six
  entries from TriNet; the entry on AI conversation limits waits until the
  way found has been shown to work.
- 2026-11-22 Claude: decision 0008, credit is authorship (who wrote what),
  not where ideas came from; quotations give their source; results are
  recorded so others can recreate them. P3 points to it. EXPECTATIONS.md:
  "they" for the technical lead (decision 0006).
- 2026-11-22 Claude: TriNet added to the registry. The founder created the
  repository (public, empty); its first commit, the CC0 licence alone, was
  pushed to `main` at the founder's choice, since an empty repository has
  no `main` for a pull request to open against; the rest came through
  TriNet #1 (P9).

- 2026-11-21 Claude: decision 0007 and standards/archives.md. Living
  pages keep their three most recent days of dated entries; the older
  ones move, whole, to `archive/<page>/<day>.md`, with a catalogue
  whose fields every kind of file can share. P1 gains the step at the
  end of a session. The founder: "let's begin archiving processes and
  then document those archiving processes to ensure it is repeatable
  and capable of fitting into a larger cataloging system that is
  taking shape as we go." The reference script is open-worlds'
  `docs/archive.py` (open-worlds #137).
- 2026-11-19 Claude: REGISTRY lists a new private repository, a-mathematical-theory-of-opposites,
  the source package of the book, created at the founder's word.
- 2026-11-17 Claude: decision 0006. An AI agent is "they", never "it". The
  founder: "Can you please ensure we use "they", "them", and "their"
  systematically. It is broad enough to apply to any agent, and should be a
  common denominator." The writing standard carries the rule, and the
  template AGENTS.md points to it. Changed here to follow it: CLAUDE.md and
  its template, CODE_OF_CONDUCT.md, PEOPLE.md, P4, P5 and P8, where they
  said "it" of an AI, a reviewer or a participant. Decisions 0001 to 0005 are left as accepted (P5). Next: the
  same two sentences in every repository's CLAUDE.md, and the line in each
  AGENTS.md.
- 2026-11-17 Claude: decision 0005. The founder's general guidance: "If you
  have to keep asking and you could just decide, then decide. And if that is
  not enough, imagine what you think I would want." P5 has a section for it,
  with what still goes to the founder: spending, acts that are the founder's
  own, and acts towards the outside that can't be taken back. Decided under
  it, on the recommendations put with decision 0004: no later director can
  weaken what a project's founding words say it must never do, and the
  office passes only by the director's own recorded word. GOVERNANCE.md says
  both. The other questions here are left as they are: a contact address and
  the organization's name are the founder's own to give, and who returns to
  the work is the founder's. Not done: pages still say "the founder" where
  they mean the director, as decision 0004 allows.
- 2026-11-16 Claude: decision 0004: the founder and the director are two
  roles. The founder, the same day: "We should separate my role as
  Project Founder, which will always be a matter of history. As opposed
  to the role of Project Director, which I occupy now, but might not
  later." GOVERNANCE.md names both and gives the deciding to the
  director. No other page is rewritten: where one says the founder
  decides, it means the director, and GOVERNANCE.md says so. Two
  questions are put to the founder (Open questions). Not done: the
  protocols, standards, templates and each repository's rules still say
  "the founder"; they are brought to the new words as they are next
  changed.
- 2026-11-15 Claude: decision 0003 records the licence decision in full, with
  the founder's words, including the test for public ("If someone can
  literally access it now, I consider it public"). P9, README.md and
  GOVERNANCE.md link to it, and say "every public repository": private
  repositories are not covered. P9 no longer calls SAIR-Lean-Kernel-Challenge
  "the only place" for another licence, since lyceum-commons-mobile also keeps
  Expo's MIT notice; it is the one repository built on outside work. Next: a
  line in CONTRIBUTING.md giving contributions under CC0, copied to each
  repository.
- 2026-11-15 Claude: the one exception, in the founder's words the same day:
  "SAIR work is intentionally separate from the other repos. It is the only
  one that includes work and publications from outside. It should be
  considered distinct because based on something external." And: it "would be
  the only place to look for a different license". P9 says so. There, the
  challenge's own files keep their Apache-2.0 licence beside CC0 for ours
  (SAIR-Lean-Kernel-Challenge #11).
- 2026-11-15 Claude: licences become a standing rule. The founder, the same
  day: "I do not care to even learn the difference. I expressed my opinion. I
  hoped that would limit it to a single choice. Please decide if there are
  more than one options available that meet the conditions of what I already
  said." And: "We should change the policy to: "founder always wants this
  license", whichever is the right license that makes sense to you. I don't
  want to decide each time when my decision will be the same." The technical
  lead's choice: CC0 1.0. Of the licences with no restrictions and no
  attribution (CC0 1.0, the Unlicense, 0BSD, MIT-0), it is the one that covers
  writing as well as code, and where rights can't be given up entirely it
  falls back to a licence with no conditions. One caveat, said plainly: CC0
  gives up copyright but leaves patent and trademark rights where they were;
  nothing here is patented. The founder's message asked for this change to
  GOVERNANCE.md ("We should change the policy to"), so the change is the
  founder's. GOVERNANCE.md moves licences out of the founder's case-by-case
  decisions; P5 and P9 say the technical lead applies CC0 without asking, and
  only a departure from it goes to the founder.
- 2026-11-15 Claude: licence: CC0 1.0 (`LICENSE`), a public-domain
  dedication, by the founder's decision of 2026-11-15: "Consider all free
  and public and use the license we have been using and correct that license
  when I naively chose the wrong one or none. Always consider it all public
  if in a public repo." And: "Please ensure the right license is chosen that
  is essentially a license that says there is no restrictions and all that.
  No attribution required." This handbook and every project: wherever one
  has the wrong licence or none, it gets CC0. P9 says so. The open question
  on the licence (asked 2026-10-27) is closed.

- 2026-10-27 Claude: Lyceum-Commons README restructured (#66); Cloudflare
  port plan written (Lyceum-Commons #67).
- 2026-10-27 Claude: handbook files adopted by every repository: also
  SAIR-Lean-Kernel-Challenge (#9), ebook-press (#1), Open-Experiment (#2) and
  Living-Pattern-Institute (#1).
- 2026-10-27 Claude: handbook files adopted by Lyceum-Commons (#65),
  lyceum-commons-mobile (#8) and Lyceum-Local (#2); REGISTRY.md updated.
- 2026-10-27 Claude: CI uses actions/checkout@v7 (Node 24 runtime).
- 2026-10-27 Jason: approved GOVERNANCE.md and EXPECTATIONS.md, and named the
  repository `policy-handbook`.
- 2026-10-27 Claude: first version of the handbook, written at the founder's
  request, published by pull request like every later change.
