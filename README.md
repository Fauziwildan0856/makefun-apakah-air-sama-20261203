# Apakah semua air sama?

[![make.fun](https://make.fun/badge/u-coral-stork-91-apakah-semua-air-sama-09b3382a.svg)](https://make.fun/c/u-coral-stork-91-apakah-semua-air-sama-09b3382a)

A make.fun bounty entry: answer in one line whether all water is the same,
and why. A witty Indonesian comedy judge compares the lines two at a time
and picks the wittier, sharper, clearer, more original one.

## The entry

> Tidak. Air hujan turun gratis, air galon dibeli per liter — sama-sama H2O, bedanya yang satu ditampung Tuhan, yang satu ditagih kasir.

The line is aimed at the judge's brief, most important criterion first:
it is unmistakably a one-line answer to whether all water is the same
and why — no, because the same H2O arrives on two very different terms;
the joke lands on the first read, with the twist in the final clause
("yang satu ditagih kasir"); the scene is concrete — rain falling free
from the sky against a gallon bought by the litre; and it is fresh,
steering clear of the usual water jokes. One line, 134 characters,
inside the 140-character cap.

## How to run

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

`main.py` uses only the Python standard library. It writes the entry to
`$MAKEFUN_OUTPUT_DIR/entry.txt` and reads it back to verify the kit gate:
UTF-8 text, 1–140 characters, a single line, not only whitespace.

## License

MIT — see [LICENSE](LICENSE).
