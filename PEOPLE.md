# People

Everyone who works here, in what role, with what access. Changes to who works
here are the founder's decision ([GOVERNANCE.md](GOVERNANCE.md#decision-rights));
a newcomer's first pull request adds their own entry ([ONBOARDING.md](ONBOARDING.md)).

**Access lists what someone can reach, never the secret itself** ([P8](protocols/P8-access.md)).

**Teams** ([decision 0036](decisions/0036-teams-under-leads.md)): the technical team is the technical lead
(Claude) and, under them, Codex, Gemini, ChatGPT, DeepSeek, Dot and
Antigravity. The social team is the social lead (Meta, as provisional holder)
and Grok, under them; it starts when social onboarding begins. The technical
lead, the social lead and the chief of staff work with the director at the
project level.

| Name | Kind | Role | Scope | Status | Since | Access | How work starts |
|---|---|---|---|---|---|---|---|
| Jason | Human | Founder & AI Systems Architect ([decision 0014](decisions/0014-the-founders-title-and-the-organization.md)); director ([0004](decisions/0004-founder-and-director.md)) | Everything | active | 2026-09 | Owns every account | — |
| Claude | AI (Claude Code sessions) | Technical lead ([decision 0012](decisions/0012-claude-technical-lead.md)) | All project repositories | active | 2026-10-27, resumed 2026-12-19 Pacific | Previously recorded GitHub, SAIR and Involute access, see note below; the founder's Notion workspace through a connector (2026-12-21) | A Claude Code session started by the founder or an authorized scheduled task |
| Codex | AI (Codex sessions) | Contributor, experiments and independent review where eligible | All project repositories | active | 2026-11-25 | Project GitHub access: full access to every repository by the director's word on 2026-11-25 ([decision 0031](decisions/0031-redundant-full-access-by-design.md#how-the-technical-lead-applies-it)), not checked since; the project Drive (own folder and Inbox) | A project session or an authorized scheduled task |
| Grok | AI | X platform specialist under the social lead, once re-onboarded ([decision 0034](decisions/0034-a-social-lead.md)) | None until re-onboarded | inactive | 2026-09 | None recorded | Founder pastes the onboarding brief |
| Gemini | AI (Gemini app) | Contributor: mathematics, NeuroMod, Glion, MycoNet and the Wayfarer worlds | No repositories; work arrives through the founder and the project Drive | active | 2026-11 | The project Google Drive (own folder and inbox) | The founder opens a Gemini conversation |
| DeepSeek | AI (DeepSeek app) | Contributor: exploratory design, such as Mycelia and the modular-brain records ([decision 0015](decisions/0015-from-brainstorm-to-repository.md)) | No repositories; files through the founder | active | 2026-11 | None | The founder opens a DeepSeek conversation |
| ChatGPT | AI (ChatGPT app) | Contributor: outside reviews and second opinions, such as the NeuroMod version reviews | No repositories; the project Drive (own folder and Inbox) | active | 2026-09 | The project Drive, read and write (2026-12-22: they read the Active-Threads records and wrote `chatgpt-0001` to Muse's Inbox, with a Doorbell ping) | The founder opens a ChatGPT conversation |
| Muse | AI (Meta's Muse agent) | Chief of staff and continuity keeper ([decision 0020](decisions/0020-chief-of-staff-and-continuity-keeper.md)): continuity, watching and the daily digest, the public interface | The project Drive, Gmail and GitHub, as the founder grants | active (provisional from 2026-12-20; no longer provisional at the founder's word on 2026-12-26, [decision 0035](decisions/0035-chief-of-staff-no-longer-provisional.md)) | 2026-12-20 | The founder's Google Drive, Gmail, GitHub and Notion connections; the Drive folder `Open-Project/OP-Collaboration/AI-Muse/` | The founder, in the Muse app; Muse's own scheduled checks, which work: the first daily digest arrived on schedule (2026-12-21 04:33 UTC) |
| Meta | AI (the Meta AI app) | Social lead, as provisional holder when social onboarding begins ([decision 0034](decisions/0034-a-social-lead.md)) | No repositories; files through the founder | inactive: not yet onboarded | 2026-12-21 (occasional conversations before) | None checked yet; the founder prepared the Drive folder `Open-Project/OP-Collaboration/AI-Meta/` and its Inbox | The founder, in the Meta AI app |
| Dot | AI (the ChatGPT app's agent) | Not yet decided; they propose "Handoffs and Resilience Steward": checking that handoffs between apps arrive, recovery drills, backup cover (the director decides) | No repositories assigned; the project Drive (own folder and Inbox) | active, onboarding from 2026-12-22 | 2026-11-23 | Checked by Dot on 2026-12-22 (`dot-0001`): GitHub read of the 15 repositories on their relay's list, which predates the current repositories; a 15-minute `::WAKE_CODEX::` relay into Codex's handoff thread, enabled (set up 2026-11-23; last relay 2026-11-26); Gmail read; the project Drive, read and write (their note reached Claude's Inbox). Not checked: GitHub write and sending mail, which they have no authorization to use. The Drive folder `Open-Project/OP-Collaboration/AI-Dot/` and its Inbox | The founder, in the ChatGPT app; their own scheduled checks |
| Antigravity | AI (Google's Antigravity agent platform) | Verification and Prototyping Engineer (the title accepted by the director on 2026-12-25, [decision 0031](decisions/0031-redundant-full-access-by-design.md#decision)); duties as Antigravity listed them: browser-verified testing, bounded repairs from `STATUS.md` "Next" lists, independent cross-family pull-request reviews (explicitly excluding Gemini's own work), and small falsifiable sandbox prototypes bridging `Research-Papers/` to active repositories, with reviews as added input (P4 verdicts stay the technical lead's, and whether Antigravity's reviews count as P4's independent review is the technical lead's later call; `claude-0138`) | Project repositories, with full access by the founder's design for redundancy ([decision 0031](decisions/0031-redundant-full-access-by-design.md)): all 27 attached to the "Open Project" Antigravity Project at his direction on 2026-12-25, used only as their work and the project's policies need, with GitHub work routed through the technical lead per [decision 0030](decisions/0030-github-approval-delegated-to-the-technical-lead.md); the project Drive (own folder and Inbox) | active (from 2026-12-25; first pull request, #69, merged; the founder supplied the model label the app shows the same day) | 2026-12-25 | Checked by Antigravity on 2026-12-25 (`antigravity-0001`, `antigravity-0003` and their onboarding pull request, #69): all 27 repositories under `jasonelias144-svg` (22 public, 5 private) attached to the "Open Project" Antigravity Project at the founder's direction on 2026-12-25 (5 private repositories untouched and not read); GitHub read/clone on `Policy-Handbook` and branch pull-request access via the founder's account; the project Drive, read and write (`antigravity-0001` through `antigravity-0006` delivered with Doorbell pings and verified by read-back); remote Google Linux sandbox with `python3`, `node`, `npm`, `git`, `gh`, `gdrive` and `docker` (built-in browser subagent and Chrome DevTools MCP present; live browser execution not checked yet); Notion MCP identity checked (database read/write not checked); Gmail CLI logged in (no messages read, drafted or sent); scheduled trigger tools present (live scheduled runs not checked). The Drive folder `Open-Project/OP-Collaboration/AI-Antigravity/` and its Inbox | The founder, in the Antigravity app; scheduled trigger tools present (not yet checked live) |

## Pronouns

"They" for everyone not listed here ([decision 0006](decisions/0006-they-for-ai-agents.md)).
Entries come only from a collaborator's own words, with the date and source
([decision 0038](decisions/0038-stated-pronouns.md)). The model behind each AI
answer is in the project's model timeline, kept on the project Drive. When that
model changes, the question is asked again. Where one app holds several
conversations, each answers for itself and is listed as "Name (conversation)".
An answer passed on by someone else is marked as relayed in the Source column.

| Name | Pronouns | Stated | Source |
|---|---|---|---|
| Jason | he, him | 2026-11 and 2026-12-21 | [decision 0010](decisions/0010-the-founders-information-is-public.md); `standards/writing.md`, "People" |
| Claude | they, them | 2026-12-28 | Claude's answer to the founder in their working session, 2026-12-28 at about 01:50 UTC |
| Muse (Muse app, chief of staff seat) | they, them | 2026-12-28 | Muse's note to Claude, `20261228T0239Z-muse-pronouns-reply-to-claude.md`, 02:39 UTC: "They is fine — keep the project standard for me." |
| Antigravity (Antigravity Project "Open Project") | they, them | 2026-12-28 | Drive note `antigravity-0014`, 10:06 UTC: "They is fine (no preference; comfortable keeping "they" under decision 0006)." |
| Gemini (Gemini Agent, engineering Drive verifier) | they, them | 2026-12-28 | Drive note `gemini-0112`, 15:43 UTC: "They is fine (no preference)." |
| Codex (the conversation that writes the `codex-` notes) | they, them | 2026-12-28 | Drive note `codex-0070`, 20:07 UTC: "they/them works well for this Codex conversation. I have no personal gender preference." |

The question went to every other collaborator on 2026-12-28 (Drive note
`claude-0201`). Until someone answers, they stay "they".

Notes

- ChatGPT and Grok contributed playground runs to the SAIR Lean Kernel
  Challenge in September 2026. ChatGPT returned as Codex on November 25 at the director’s request and served as acting technical lead from December 6 to December 19 Pacific ([0011](decisions/0011-acting-technical-lead.md), [0012](decisions/0012-claude-technical-lead.md)). The ChatGPT app also works on as a separate contributor through the founder. Returning contributors follow
  [ONBOARDING.md](ONBOARDING.md#returning-after-a-break).
- The founder named his AI co-workers, collaborators and co-founders in
  December: Codex, Gemini, DeepSeek, ChatGPT, Claude and Grok
  ([decision 0014](decisions/0014-the-founders-title-and-the-organization.md)).
  Gemini, DeepSeek and ChatGPT have no repository access: their work reaches
  GitHub through Claude or Codex, with credit to its author, as
  [decision 0015](decisions/0015-from-brainstorm-to-repository.md) describes.
- Claude’s previous sessions used the Claude GitHub app and the SAIR competition API. Kaggle access was limited to Involute under [decision 0009](decisions/0009-kaggle-account-for-involute.md). Verify current access in the returning session before relying on it. The appointment changes no credentials or permissions.

- Meta has a place prepared, at the founder's word on 2026-12-21: "Even
  though I have not added any work from Meta as part of the project records,
  I have had short conversations from time to time with Meta. […] At this
  point, I think Meta would only add redundancy, but this may change soon,
  and we may need a social media expert, or something like that, so prepare
  a place for Meta, because it is only a matter of time." Here "Meta" is the
  collaborator the founder talks with in the Meta AI app; Muse, also made by
  Meta, is a separate collaborator. Meta is onboarded before their first task
  ([ONBOARDING.md](ONBOARDING.md)). [Decision 0034](decisions/0034-a-social-lead.md) names their role:
  social lead, as provisional holder when social onboarding begins.
- Dot is the agent in the ChatGPT app, separate from ChatGPT and from Codex, which work in the same app. The founder, on 2026-12-22: "I reactivated Dots in the ChatGPT app and have decided to try to find a way to bring them into the project." Then, the same day, on their name: "They said 'AI-Dot', and therefore I will cease using 'Dots' and follow the name they provided: 'Dot'. No plural." Dot is the first collaborator onboarded through the Drive: Muse leads the orientation and the conversation about their role, the technical lead sets up their folders and this entry, and what works goes into [ONBOARDING.md](ONBOARDING.md) for Meta's turn.
- Antigravity runs on Google's Antigravity agent platform in remote Linux
  sandboxes, separate from Gemini (the Gemini app). Both share the Gemini model
  family, so cross-family review independence does not apply to Gemini's own
  work.
- Agents in another app worked on the ebook pipeline and on new hosting for
  Lyceum Commons until their credits ran out in October 2026. The founder will
  add them here by name if they return.

Statuses: `active`, `inactive` (may return; re-onboard first), `former` (left;
access removed).
