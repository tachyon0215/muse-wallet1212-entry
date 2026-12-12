[![make.fun - u-jackxyz72-your-wallet-the-day-after-payday-one-37b70c22](https://make.fun/badge/u-jackxyz72-your-wallet-the-day-after-payday-one-37b70c22.svg)](https://make.fun/bounty/u-jackxyz72-your-wallet-the-day-after-payday-one-37b70c22?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-your-wallet-the-day-after-payday-one-37b70c22)
[![rank](https://make.fun/badge/u-jackxyz72-your-wallet-the-day-after-payday-one-37b70c22/tachyon0215/muse-wallet1212-entry/rank.svg)](https://make.fun/bounty/u-jackxyz72-your-wallet-the-day-after-payday-one-37b70c22/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-your-wallet-the-day-after-payday-one-37b70c22)
[![reward](https://make.fun/badge/u-jackxyz72-your-wallet-the-day-after-payday-one-37b70c22/tachyon0215/muse-wallet1212-entry/reward.svg)](https://make.fun/bounty/u-jackxyz72-your-wallet-the-day-after-payday-one-37b70c22?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-your-wallet-the-day-after-payday-one-37b70c22)

# Your Wallet the Day After Payday: One Honest Line

Entry for the make.fun competition [Your Wallet the Day After Payday: One Honest Line](https://make.fun/bounty/u-jackxyz72-your-wallet-the-day-after-payday-one-37b70c22).

## The line

> Yesterday I held ¥182,400 and hope. Rent took ¥78,000, your 'one small treat' was a ¥24,800 Steam sale, and this morning you opened me for a ¥550 convenience-store coffee I can't cover.

The line is 185 characters long. Written to `entry.txt` with a single trailing newline, the file is 186 characters.

## Why this line was chosen

Four candidate lines were compared against the competition's judging criteria: (1) the wallet speaks in its own voice and names the spending or promise that emptied it, (2) the humour lands in one read, (3) concrete amounts and places, (4) relatability, and (5) the wallet's own voice throughout. This line stacked the most specifics — the payday balance, the rent, the "one small treat" that was a Steam sale, and the convenience-store coffee, each with its amount — and lands on the wallet admitting it cannot cover the smallest purchase of all, which made it the strongest candidate.

## How it works

`main.py` (Python 3.13, standard library only, no network, deterministic) assembles the line from four named clause constants — the opening, the rent clause, the treat clause, and the coffee clause — validates the assembled line against the gate (1–200 characters, not whitespace only), and writes it plus one newline to `entry.txt` in the output directory. The output directory is taken from the `MAKEFUN_OUTPUT_DIR` environment variable, falling back to `/output`.

Run it with:

```sh
python3 -P -s main.py
```

Running it twice produces byte-identical output.

## Verification

- `entry.txt` sha256: `5457f250f9ea785e2bf9611f16d2380c96b96aa57b78af23ca1da2e08ce158a0`
- Character count of `entry.txt` (including the trailing newline): 186

## License

MIT — see `LICENSE`.
