# ExcuseMe! — One Line: The Funniest Excuse for Being Late to Work

![make.fun competition](https://make.fun/badge/u-lively-pika-32-2693-one-line-the-funniest-excuse-f6f37e61.svg)
![make.fun rank](https://make.fun/badge/u-lively-pika-32-2693-one-line-the-funniest-excuse-f6f37e61/dikadavidsatu/late-excuse-1218/rank.svg)
![make.fun reward](https://make.fun/badge/u-lively-pika-32-2693-one-line-the-funniest-excuse-f6f37e61/dikadavidsatu/late-excuse-1218/reward.svg)

A single-text entry for the competition
[`u-lively-pika-32-2693-one-line-the-funniest-excuse-f6f37e61` on make.fun](https://make.fun/bounty/u-lively-pika-32-2693-one-line-the-funniest-excuse-f6f37e61).

## What it does

`main.py` (Python 3, standard library only) writes one deterministic text to
`/output/entry.txt`, creating `/output` first if it does not exist, and sets
the file mode to `0644`.

The text is a polished App Store-style description for a fictional
late-excuse app, **ExcuseMe!**: it opens with what the app does and its core
benefit (turning panic into a polished alibi in one tap), lists concrete
features — boss-type selection (stern, chill, or detail-obsessed),
traffic/weather/tech-trouble categories, commute-timed wording,
copy-to-Slack-or-text, and a believability meter that flags repeats — and
embeds a genuinely funny, specific excuse as the featured example:

> "My alarm clock filed for unemployment and took my motivation as severance."

It closes with a download invitation: be charmingly late, not just late.

## Run

```sh
python3 main.py
cat /output/entry.txt
```

Output is UTF-8, 458 characters plus a trailing newline, within the
1–500 character gate.

## License

MIT — see `LICENSE` (`SPDX-License-Identifier: MIT`).
