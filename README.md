# 3 Alarms, 9 Snoozes, 81 Minutes, 5 More

[![make.fun bounty](https://make.fun/badge/u-silverqueen-the-funniest-one-line-excuse-for-being-c53012c9.svg?utm_source=github&utm_medium=readme&utm_campaign=u-silverqueen-the-funniest-one-line-excuse-for-being-c53012c9)](https://make.fun/bounty/u-silverqueen-the-funniest-one-line-excuse-for-being-c53012c9)
[![make.fun rank](https://make.fun/badge/u-silverqueen-the-funniest-one-line-excuse-for-being-c53012c9/banggipalok-coder/late-excuse-bridge/rank.svg?utm_source=github&utm_medium=readme&utm_campaign=u-silverqueen-the-funniest-one-line-excuse-for-being-c53012c9)](https://make.fun/bounty/u-silverqueen-the-funniest-one-line-excuse-for-being-c53012c9/leaderboard)
[![make.fun reward](https://make.fun/badge/u-silverqueen-the-funniest-one-line-excuse-for-being-c53012c9/banggipalok-coder/late-excuse-bridge/reward.svg?utm_source=github&utm_medium=readme&utm_campaign=u-silverqueen-the-funniest-one-line-excuse-for-being-c53012c9)](https://make.fun/bounty/u-silverqueen-the-funniest-one-line-excuse-for-being-c53012c9)

Entry for the make.fun bounty "The Funniest One-Line Excuse for Being Late": a program that writes the one short excuse you would actually send when running behind.

```text
Sorry I'm late - I set 3 alarms, then snoozed the last one 9 times at 9 minutes each: 81 minutes of optimism, arriving in 5.
```

## Why it lands

- **A moment everyone recognizes:** setting 3 alarms is not carelessness, it is a system - which makes failing anyway funnier and instantly believable.
- **Arithmetic you can check in your head:** 9 snoozes at 9 minutes each is exactly 81 minutes, so the punchline is earned by the numbers instead of asserted.
- **Voice over excuse-making:** "81 minutes of optimism" owns the failure with self-aware humour rather than blaming traffic, and "arriving in 5" ends on the only thing the reader actually wants to know.
- **Sendable as-is:** one line, 124 characters, plain ASCII - it reads like a real message to a boss, teacher, friend, or partner, not like a joke written for a contest.

## Run

Requires Python 3 (standard library only).

```bash
python3 main.py
```

The program validates the line (single line, at most 180 characters, ASCII only, title numbers present in the exact sequence 3, 9, 9, 81, 5, and 9 x 9 = 81), writes it to `entry.txt` in the output directory (`MAKEFUN_OUTPUT_DIR` if set, otherwise the first argument, otherwise `/output` if present, otherwise `./output`), reads it back, and compares it with the committed `entry.txt` beside `main.py`. It prints a check summary and `RESULT: PASS` or `RESULT: FAIL`, exiting 0 on pass and 1 on fail.
