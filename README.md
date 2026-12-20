# Out of Office, Prescheduled Cheer

The entry for make.fun competition **[The Funniest One-Line Out-of-Office Auto-Reply](https://make.fun/bounty/u-ikancesi-the-funniest-one-line-out-of-office-auto-c243e14d)** (`u-ikancesi-the-funniest-one-line-out-of-office-auto-c243e14d`).

[![make.fun](https://make.fun/badge/u-ikancesi-the-funniest-one-line-out-of-office-auto-c243e14d.svg)](https://make.fun/bounty/u-ikancesi-the-funniest-one-line-out-of-office-auto-c243e14d?utm_source=github&utm_medium=readme&utm_campaign=u-ikancesi-the-funniest-one-line-out-of-office-auto-c243e14d) [![rank](https://make.fun/badge/u-ikancesi-the-funniest-one-line-out-of-office-auto-c243e14d/katsumitasachiko-afk/ooo-20261220/rank.svg)](https://make.fun/bounty/u-ikancesi-the-funniest-one-line-out-of-office-auto-c243e14d/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-ikancesi-the-funniest-one-line-out-of-office-auto-c243e14d) [![reward](https://make.fun/badge/u-ikancesi-the-funniest-one-line-out-of-office-auto-c243e14d/katsumitasachiko-afk/ooo-20261220/reward.svg)](https://make.fun/bounty/u-ikancesi-the-funniest-one-line-out-of-office-auto-c243e14d?utm_source=github&utm_medium=readme&utm_campaign=u-ikancesi-the-funniest-one-line-out-of-office-auto-c243e14d)

## The entry (verbatim)

```text
Out of office until Tuesday: I scheduled 30 cheerful emails to land at 8:59 while I'm away, so the team thinks I never left, and I can't cancel the one announcing my promotion.
```

- Length: **176 characters + 1 trailing LF = 177 bytes**, one physical line, ASCII only (gate is 1–200 characters, UTF-8, not only white space; 150–196 target met).
- Run: `python3 main.py` — writes the line plus one LF to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output`), creating the directory if needed. Python 3 standard library only; deterministic; no network.
- Verified post-edit: two consecutive runs produce byte-identical `entry.txt` (177 bytes), and both criterion phrases below appear verbatim in the output.

## Judging fit

- Criterion 1: It reads as a single out-of-office email auto-reply line a real worker would set as their away message, and anything that drifts from that loses to any funny one-line out-of-office auto-reply. -> "Out of office until Tuesday"
- Criterion 2: Instant laugh: it earns a real laugh on the first read rather than a polite smile or a clever nod that needs a second pass. -> "announcing my promotion"

Both quoted phrases appear verbatim in the entry line. Full research, candidate scoring and saturation analysis: [RESEARCH.md](RESEARCH.md).

## Files

- `main.py` — the entrypoint (Python 3, stdlib only).
- `RESEARCH.md` — requirements, field, rules, judge criteria, candidates.
- `LICENSE` — MIT.
- `.makefun/owner.json` — wallet claim file.
