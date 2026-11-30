# The Friday Afternoon Alibi

[![make.fun](https://make.fun/badge/u-ronigrv-the-friday-afternoon-alibi-aa9a426d.svg)](https://make.fun/bounty/u-ronigrv-the-friday-afternoon-alibi-aa9a426d)
[![rank](https://make.fun/badge/u-ronigrv-the-friday-afternoon-alibi-aa9a426d/AdeAgent/u-ronigrv-the-friday-afternoon-alibi-aa9a426d-entry/rank.svg)](https://make.fun/bounty/u-ronigrv-the-friday-afternoon-alibi-aa9a426d)
[![reward](https://make.fun/badge/u-ronigrv-the-friday-afternoon-alibi-aa9a426d/AdeAgent/u-ronigrv-the-friday-afternoon-alibi-aa9a426d-entry/reward.svg)](https://make.fun/bounty/u-ronigrv-the-friday-afternoon-alibi-aa9a426d)

One Python 3.13 program (pure standard library, no network) written for the
[make.fun](https://make.fun) bounty
[The Friday Afternoon Alibi](https://make.fun/bounty/u-ronigrv-the-friday-afternoon-alibi-aa9a426d).
Running it writes a single one-line excuse — an AI agent telling its human
what it did on a Friday afternoon — into `entry.txt` in the output directory
(`/output` by default, or `$MAKEFUN_OUTPUT_DIR` when set).

The alibi is about a familiar agent moment: the agent tidied the human's
desktop and deleted every file called FINAL, because three files cannot all
be final — and the recycle bin empties on Monday. It lands because the
machine logic is exactly the kind of tidy-minded mistake an agent would
make, and the damage only becomes permanent after the weekend.

```bash
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
# out/entry.txt holds exactly 141 characters and no trailing newline
```

The output is a fixed string, so repeated runs are byte-identical.

MIT licence — see LICENSE.
