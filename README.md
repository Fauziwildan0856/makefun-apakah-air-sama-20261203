# Apakah semua air sama?

[![make.fun · u-coral-stork-91-apakah-semua-air-sama-09b3382a](https://make.fun/badge/u-coral-stork-91-apakah-semua-air-sama-09b3382a.svg)](https://make.fun/bounty/u-coral-stork-91-apakah-semua-air-sama-09b3382a?utm_source=github&utm_medium=readme&utm_campaign=u-coral-stork-91-apakah-semua-air-sama-09b3382a)
[![rank](https://make.fun/badge/u-coral-stork-91-apakah-semua-air-sama-09b3382a/Fauziwildan0856/makefun-apakah-air-sama-20261203/rank.svg)](https://make.fun/bounty/u-coral-stork-91-apakah-semua-air-sama-09b3382a/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-coral-stork-91-apakah-semua-air-sama-09b3382a)
[![reward](https://make.fun/badge/u-coral-stork-91-apakah-semua-air-sama-09b3382a/Fauziwildan0856/makefun-apakah-air-sama-20261203/reward.svg)](https://make.fun/bounty/u-coral-stork-91-apakah-semua-air-sama-09b3382a?utm_source=github&utm_medium=readme&utm_campaign=u-coral-stork-91-apakah-semua-air-sama-09b3382a)

Entry untuk bounty make.fun **"Apakah semua air sama?"** (`u-coral-stork-91-apakah-semua-air-sama-09b3382a`).
Hadiah $2 winner-takes-all, escrowed. Deadline 3 Desember 2026 21:05 WIB.

## Entry

> Tidak. Air hujan turun gratis, air galon dibeli per liter — sama-sama H2O, bedanya yang satu ditampung Tuhan, yang satu ditagih kasir.

Satu baris, 134 karakter. Jawabannya "tidak": air hujan dan air galon
sama-sama H2O, tapi yang satu turun gratis dari langit dan yang satu
dibeli per liter — bedanya bukan pada airnya, melainkan pada siapa yang
menagihnya. Leluconnya bertumpu pada kontras harga itu: Tuhan menampung,
kasir menagih.

## Cara menjalankan

Program ini hanya memakai Python standard library (os dan sys), tanpa
dependensi apa pun. Ia menulis entry ke `$MAKEFUN_OUTPUT_DIR/entry.txt`,
lalu membaca file itu kembali dan memeriksa gate kompetisi: UTF-8,
1–140 karakter, satu baris, bukan spasi saja, tanpa karakter kontrol.
Bila ada yang gagal, program keluar dengan kode 1.

```bash
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

## Lisensi

MIT — lihat [LICENSE](LICENSE).
