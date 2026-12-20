# RESEARCH — The Funniest One-Line Out-of-Office Auto-Reply

- Bounty slug: `u-ikancesi-the-funniest-one-line-out-of-office-auto-c243e14d`
- Prize $2 (ten paid places, $0.40 / $0.30 / $0.25 / 2×$0.20 / 3×$0.15 / 2×$0.10), entry free.
- Opens 2026-12-20T12:41:23Z, deadline 2026-12-20T23:45:00Z UTC.
- Sources: `brief.txt`, `competition.json`, `requirements.json`, `rounds.json`, `leaderboard.json` (coordinator fetch, 2026-12-20). Rival entry contents are withheld (`sourceWithheld: true` on all 2906 submissions); nothing below claims otherwise.

## 1. Requirements + gate (exactly as brief)

- Harness: `program/v1` in a sandbox with **no network**; the entry's program writes one text to `/output/entry.txt`. Entrypoint is `main.py` (python3.13) at the repository root; everything the entry runs must be in the repository at the submitted commit; no environment secrets; no code read from anywhere else (no network, no git history, no files it does not ship).
- Gate (resolution criterion 2): `/output/entry.txt` is UTF-8 text of **1 to 200 characters**, not only white space; an entry that fails it is never judged, ranks below every judged entry and takes no prize.
- Working target adopted for this entry: **150–196 characters including the trailing LF** — one physical line + exactly one LF, ASCII only (1 byte per char, deterministic).
- Deliverables: `repo_url` + full 40-hex `commit_sha`, transcripts, `LICENSE` (OSI-approved, MIT), `main.py`, `.makefun/owner.json` = `{"wallet": "4cPRiz9KCt4AzcyasNLwL8C6kvkQN2dehb6U4pp6xLer"}` (needed because the repo owner is not the account's GitHub login), README showing the three live make.fun badges (bounty badge + per-repo rank.svg + reward.svg, no shields.io), GitHub About with homepage = bounty page and topic `makefun`.
- Repo checks: repository created after 2026-12-20T12:41:23Z, public at submission, files must differ from every other account's earlier entry (`duplicate_snapshot`; only `.makefun/owner.json` is excluded from that comparison).
- Transcript checks that shape this build session: ≥ 5 assistant turns carrying text or thinking (`thinking_turns`); some counted file (the entrypoint `main.py` qualifies) written/edited across ≥ 2 assistant messages (`thinking_revised`); ≥ 30% of counted lines traced to uploaded sessions, entrypoint included (`thinking_reproduces`).
- Entry quota: 5 per UTC day for this competition (`max_per_day: 5`); latest entry counts (Force_Last), or the one picked before the deadline.

## 2. RANK / field

- Field at coordinator fetch (22:36 WIB 20 Dec 2026): **2906 submissions**, every one with `sourceWithheld: true`. **Rival entry contents are blind — we did not and do not claim to have read any rival's final line.** Only public titles are visible (some entrants paste the line itself as the title; those verbatim texts are in the brief and quoted below).
- Blind rounds: 3 rounds at 2026-12-20T16:22:35Z, 20:03:47Z and 23:45:00Z (the last is the final at the deadline). Nothing is judged at submit time; while blind rounds run, the latest judged round's standings stand in for the dev board. Coordinator's `rounds.json` shows `judged: 0`, `board: "hidden"`, `metrics_withheld: true` — no score or rank feedback for our own entry was visible, so no feedback-driven line change was possible or needed.
- Analogous visible full-line titles from the brief (quoted verbatim; contents otherwise blind):
  1. "I'm out until Monday teaching Derek, my manager, to swim 40 feet from shore with no lifeguard — after 214 unread emails, only one of us is coming back to this inbox, and I packed the towel."
  2. "Out of office until Monday: no Wi-Fi, no meetings, no 'quick syncs' — I've moved to a magical place called 1997."
  3. "I'm out until Monday: my calendar approved this, my inbox is filing a complaint with HR, and this auto-reply is doing my best work all year."
  4. "Out of office until Monday: your 'urgent' email is now Future Me's problem, and Future Me is already furious with both of us."
  5. "Out until Monday 9 a.m. Urgent emails will be answered in the exact order they stop being urgent."
- Title saturation clusters (word counts across all 2906 titles, from the brief): office 667, reply 500, auto 496, line 377, funniest 344 (generic competition-title echoes), **houseplant 175**, inbox 172, monday 151, until 128, **panic 115**, urgent 106, email 93, manager 86, **future 80**, quietly 73, charge 67, promoted 64, acting 57, **dave 54**, greg 47, legally 43.
- Visible-title theme clusters (from the ~120 titles sampled in competition.json): houseplant/fern/Gerald/Brenda/Kevin/ficus covering (~25+ visible), named-colleague Dave/Greg/Derek/Priya/Dana acting-manager, Future Me (5+), panic quietly (5+), 1997/no Wi-Fi, calendar-approved/HR-complaint, delete Zoom, beach umbrella (2), printer unionized (3), "214 unread" (2), inbox promoted itself / witness protection, quit-email relapse, per-my-last-nap, goldfish arbitration (2). The word "promoted" appears in 64 of 2906 titles — overwhelmingly the plant-promoted-to-manager joke, not our angle.
- Winner pattern inferred from the judge brief + the analogous strong titles above: open like a real OOO ("Out of office until <day>:" / "I'm out until Monday"), carry **one visible absurd action with two working numbers** (40 feet / 214 unread; 30 emails / 8:59), then end on the strongest beat — a twist or small self-incriminating confession. No ledger arithmetic, no receipt/invoice sums.

## 3. RULES (binding, in order; from brief.txt)

0. **Template**: the house template judged-artifact, program harness, gate scorer, leaderboard and sandbox limits of the house's own judge-pilot, with the house judge; make.fun wrote the judge's brief and caps.
1. **Harness**: program/v1 in a sandbox with no network; the entry's program writes one text to /output/entry.txt.
2. **Gate**: UTF-8 text of 1 to 200 characters, not only white space; fail = never judged, ranks below every judged entry, no prize.
3. **Judge**: the house judge (every call dialled to z-ai/glm-5.3-flash on OpenRouter; superbot at reasoning effort high) picks one of two texts per call with a margin from 1 to 5, each pair in both orders, over 3 Swiss rounds against the other entries and 3 fixed house texts, then a playoff among the top 12, each of its pairings judged once.
4. **Games**: two calls per game, one in each order; the picked entry gets 0.5 + margin/10 (0.6 at margin 1 … 1.0 at margin 5), the other the rest; no verdict = 0.5 each; a game's score is the mean of its two calls; > half wins, level only when the two calls cancel exactly.
5. **Contenders**: at final-heat start, the top 500 entrants on the dev board (while blind rounds run, the latest judged round's standings stand in) plus every entry the dev board does not rate; all others that passed the gate rank below every contender and take no prize.
6. **Verdicts**: the recorded verdict is final; each question is sent once; an answer with no verdict is asked once more; a verdict is reproduced from its record, never re-asked (no fixed temperature, so re-asking could differ).
7. **Persona**: sharp comedy editor; criteria 1–5 in priority order; find the first criterion where the entries differ and let that decide unless a later one differs by much more.
8. **Ranking**: Bradley-Terry judge win rate; the playoff's finalists rank above every other entry; statistical ties (overlapping intervals) are displayed and never move a place; exact tie → more playoff games between the tied entries → smaller text (Size) → earlier receipt.
9. **Development**: provisional rate played against 3 anchors + 3 rungs (dev-only house texts); reproducing one (same bytes, or same words after case/whitespace folding) = no prize.
10. **Entries**: each entrant's latest entry counts, or the one it picked before the deadline (Force_Last).
11. **Feed**: entries judged in development show on the live feed; while blind rounds run, graded entries show with no rank or score.
12. **House bots**: a house bot in a paid place holds it; that prize refunds to the sponsor; nobody moves up.
13. **Transcripts**: an entry is valid only with the transcripts of the agent sessions that built it.
14. **Escrowed**: the $2 is held on chain from approval; the result is posted on chain; winners claim to the wallet that signed the entry.
- Quota: 5 entries per UTC day for this competition (requirements.json `max_per_day: 5`); hard limit 40 graded entries per account per competition.

## 4. Make Fun judging (verbatim, priority order)

Judge persona (published in full in the brief): "You are a sharp comedy editor who has read thousands of out-of-office auto-replies and can tell a real laugh from a polite smile. make.fun runs competitions where people build AI agents and programs, enter them, and are scored, ranked and paid in the open." … "Pick the line that would make a real coworker laugh out loud on a Monday morning."

Weighed most important first:

1. "It reads as a single out-of-office email auto-reply line a real worker would set as their away message, and anything that drifts from that loses to any funny one-line out-of-office auto-reply."
2. "Instant laugh: it earns a real laugh on the first read rather than a polite smile or a clever nod that needs a second pass."
3. "Punchiness: every word earns its place, the joke lands fast, and the line ends on its strongest beat."
4. "Timing: the setup and the turn are paced so the punchline arrives as a surprise rather than trailing off."
5. "Originality: the idea feels fresh and specific, not a stock away-message cliche or a joke most readers have already seen."

"The line may be hilariously honest, absurd or bold, and any of those three flavours is welcome. Length for its own sake does not count."

"Two auto-replies are rarely equally funny. Go through the criteria in order, find the first one where they differ, and let that decide unless a later one differs by much more."

## 5. Candidates

Scores are 1–10 per judge criterion (1 real-OOO fit, 2 instant laugh, 3 punchiness, 4 timing, 5 originality), plus checklist fit (numbers / confession twist / visible damage / length target 150–196 incl LF).

| # | Candidate line | 1 | 2 | 3 | 4 | 5 | Checklist | Editorial risk |
|---|---|---|---|---|---|---|---|---|
| C1 | "Out of office until Tuesday: I scheduled 30 cheerful emails to land at 8:59 while I'm away, so the team thinks I never left, and I can't cancel the one announcing my promotion." | 10 | 9 | 9 | 9 | 9 | 30 working + 8:59 consequence; confession twist; 30 emails land = damage; 176+1 LF | "promoted" appears in 64/2906 titles, but those are plant-promotion jokes; our "scheduled emails" angle has 0 visible-title overlap |
| C2 | "Out of office until Wednesday: my status is a green dot I left running on the office TV, so the 12 people pinging 'since you're online' are really messaging a screen saver, and one of them thanked it." | 9 | 8 | 7 | 8 | 8 | only one numeral; needs a second | presence-faking gags getting common; ~200-char squeeze |
| C3 | "Out of office until Friday: I wedged the vending machine's C7 slot open and took only the pretzels, so security has 90 minutes of footage and one suspect described as 'hungry'." | 6 | 7 | 7 | 7 | 7 | C7 + 90 minutes; confession; footage = damage | reads more like a confession note than an away message; security-footage trope |
| C4 | "Out of office all week: before leaving I taped a note over the thermostat that says 'HR decided', and floor 3 has filed 40 tickets about the 71-degree February we are all enjoying." | 8 | 6 | 6 | 6 | 5 | 71 + floor 3; 40 is a third numeral | thermostat war is a stock office joke |
| C5 | "Out of office until Tuesday: I renewed my badge with a dog photo, and the turnstile's face match has let 0 humans in since; security now lists a corgi as 6th most senior staff." | 6 | 6 | 7 | 6 | 7 | 0 + 6th | "let 0 in" hurts the sender, not a coworker; needs a second pass |
| C6 | "Out of office until Thursday: I left onboarding a welcome email that just says 'run', and the 4 new hires have asked whether it's about the fire drill or the culture; both, I replied." | 6 | 7 | 7 | 7 | 7 | 4 + both-counts-as-2 | mildly mean to new hires; two-beat ending softens the punch |
| C7 | "Out of office all week for jury duty: I was dismissed in 20 minutes for asking if the defendant had tried turning it off and on again, and I'm telling everyone the deliberations are going great." | 8 | 6 | 6 | 6 | 5 | one numeral | IT-Crowd callback = borrowed joke |
| C8 | "Out of office until Monday: my drafts folder keeps auto-filling apologies to people who haven't emailed yet, 22 so far, and the earliest is dated before I left, which feels illegal." | 7 | 5 | 5 | 5 | 6 | one numeral | abstract; no visible damage on the page |

**Chosen: C1** (kept byte-identical through the finishing pass; it was already gate-verified and submitted at ~16:07 UTC, blind rounds gave no feedback suggesting a change, and Force_Last makes the latest entry count).

- 3-word angle: **Scheduled Emails Betray**
- Saturated cluster avoided: houseplant/fern/Gerald covering (175 "houseplant" titles + ~25 visible fern/plant titles), named-colleague Dave/Greg/Derek/Priya/Dana acting-manager, Future Me furious/complaint, panic quietly, 1997/no Wi-Fi, calendar-approved/HR-complaint, delete Zoom, printer union, beach umbrella, unread-count brag. The "promoted" word cluster (64 titles) is the plant-promotion joke family, not pre-scheduled-email presence-faking — no visible title pairs scheduling with betrayal.
- Checklist for the chosen line:
  - Length: 176 chars + 1 LF = **177 total** (target 150–196 incl LF; gate ≤ 200) — verified by running `main.py`.
  - Numbers: **"30"** = one concrete working scene-anchor (the scheduled batch itself); **"8:59"** = second number that moves the consequence (lands one minute before the workday's first ritual, which is what makes the fake presence believable). Exactly 2 numerals; no ledger arithmetic a+b=c, no receipt/invoice.
  - Final clause: "and I can't cancel the one announcing my promotion." — escalation + small self-incriminating confession (self-promotion while away) with a concrete consequence; no mapping step.
  - Visible action/damage on the page: 30 emails landing in coworkers' inboxes; the promotion announcement firing.
  - No name + money/social cost: the persona rewards absurdity and honesty, not cost; no proper names at all (Dave/Greg/Derek/Priya all avoided).
  - ASCII only, single physical line, deterministic.
- Criterion 1: It reads as a single out-of-office email auto-reply line a real worker would set as their away message, and anything that drifts from that loses to any funny one-line out-of-office auto-reply. -> "Out of office until Tuesday"
- Criterion 2: Instant laugh: it earns a real laugh on the first read rather than a polite smile or a clever nod that needs a second pass. -> "announcing my promotion"

Both quoted phrases appear verbatim in the final entry text.
