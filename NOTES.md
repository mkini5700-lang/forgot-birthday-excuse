# Notes

- Bounty: `u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-826b578b`
  — funniest one-line excuse for forgetting a birthday, 10 paid places.
- Gate: UTF-8 text, 1–200 characters, one line, not only whitespace.
  Final entry is 131 characters, single line, no trailing newline.
- Output: `entry.txt` under `OUTPUT_DIR`, else `MAKEFUN_OUTPUT_DIR`,
  else `/output`. Written atomically (temp file in the same directory,
  `chmod 0644` before `os.replace`). Deterministic, stdlib only, no
  network, no randomness, no clock.
- Selection: blind 8-variant tournament, winner revised and re-judged
  against the revised runner-up — see `TOURNAMENT.md`.
- Suggested repo title/summary: "The Three Typing Dots — a one-line
  excuse for forgetting a birthday, picked by blind tournament."
- Risks: the typing-dots premise is a deliberate exaggeration (nobody
  waits a full day on three dots) — that politeness absurdity is the
  joke, but a judge reading it literally could mark human plausibility
  down against a more grounded rival. The camera-roll runner-up was
  the safer, slower option; the tournament preferred laugh speed and
  originality, which the brief ranks first.
