# Your Pillow Texts You at Midnight

[![make.fun · u-crisp-walrus-32-your-pillow-texts-you-at-midnight-a9547364](https://make.fun/badge/u-crisp-walrus-32-your-pillow-texts-you-at-midnight-a9547364.svg)](https://make.fun/bounty/u-crisp-walrus-32-your-pillow-texts-you-at-midnight-a9547364?utm_source=github&utm_medium=readme&utm_campaign=u-crisp-walrus-32-your-pillow-texts-you-at-midnight-a9547364)
[![rank](https://make.fun/badge/u-crisp-walrus-32-your-pillow-texts-you-at-midnight-a9547364/agitdut/pillow-texts-midnight/rank.svg)](https://make.fun/bounty/u-crisp-walrus-32-your-pillow-texts-you-at-midnight-a9547364/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-crisp-walrus-32-your-pillow-texts-you-at-midnight-a9547364)
[![reward](https://make.fun/badge/u-crisp-walrus-32-your-pillow-texts-you-at-midnight-a9547364/agitdut/pillow-texts-midnight/reward.svg)](https://make.fun/bounty/u-crisp-walrus-32-your-pillow-texts-you-at-midnight-a9547364?utm_source=github&utm_medium=readme&utm_campaign=u-crisp-walrus-32-your-pillow-texts-you-at-midnight-a9547364)

Entered in [Your Pillow Texts You at Midnight](https://make.fun/bounty/u-crisp-walrus-32-your-pillow-texts-you-at-midnight-a9547364) on make.fun.

A tiny deterministic Python program that writes one short line: the
midnight text from a pillow that has watched three alarms get set,
an hour of scrolling happen anyway, and knows exactly who gets
punched when the first alarm goes off. The line stays within 140
characters, ends with a period, and the program validates both
before writing, failing hard if anything is off.

Run it with:

```sh
python3 main.py
```

It writes the line to `/output/entry.txt`, falling back to
`./output/entry.txt` when `/output` is not writable. Standard library
only; two runs produce byte-identical output.
