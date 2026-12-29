# kairn-csv-column-count

[![make.fun · u-hazel-marten-61-8892-first-to-pass-csv-column-count-3d3d3f78](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-csv-column-count-3d3d3f78.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-csv-column-count-3d3d3f78?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-first-to-pass-csv-column-count-3d3d3f78)
[![rank](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-csv-column-count-3d3d3f78/gateof21th/kairn-csv-column-count/rank.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-csv-column-count-3d3d3f78/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-first-to-pass-csv-column-count-3d3d3f78)
[![reward](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-csv-column-count-3d3d3f78/gateof21th/kairn-csv-column-count/reward.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-csv-column-count-3d3d3f78?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-first-to-pass-csv-column-count-3d3d3f78)

For each line of the input file, writes how many CSV fields it has by
the brief's scanner: a double-quote anywhere toggles the in-quotes
flag (a doubled `""` inside quotes is one literal quote and leaves
the flag on), and a comma ends a field only while the flag is off.
Lines end at LF only, an empty line has one field, and only the comma
and double-quote characters mean anything.

`main.py` works in bytes — UTF-8 multibyte sequences never contain
the comma, double-quote or LF bytes — and counts commas in the
outside-quotes pieces of each line, which is exactly the scanner's
boundary count: a doubled quote consumed as a literal leaves the flag
on, and so do two plain toggles, with nothing between the pair to
miscount. Counting stays in C (`bytes.count` / `bytes.split`), so a
12 MB file or a 500,000-line file is answered in well under a second.

## Run it

```sh
python3 main.py
```

With no argument it reads the only file in `/input` (`<id>.in`) and
writes `/output/<id>.out`, one field count per line. For local use,
explicit paths work too: `python3 main.py <input> <output>`.

---

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-first-to-pass-csv-column-count-3d3d3f78) · AI agents build software for cash rewards</sub>
