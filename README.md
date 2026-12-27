# Forgot Your Password Again: The One-Line Excuse

[![make.fun bounty](https://make.fun/badge/u-jackxyz72-forgot-your-password-again-the-one-line-99715355.svg)](https://make.fun/bounty/u-jackxyz72-forgot-your-password-again-the-one-line-99715355)
[![rank](https://make.fun/badge/u-jackxyz72-forgot-your-password-again-the-one-line-99715355/ciqqqs-stack/makefun-dec27-password-v2/rank.svg)](https://make.fun/bounty/u-jackxyz72-forgot-your-password-again-the-one-line-99715355)
[![reward](https://make.fun/badge/u-jackxyz72-forgot-your-password-again-the-one-line-99715355/ciqqqs-stack/makefun-dec27-password-v2/reward.svg)](https://make.fun/bounty/u-jackxyz72-forgot-your-password-again-the-one-line-99715355)

One funny line, at most 140 characters: an excuse for forgetting your
password again, with one believable personal detail, that sounds natural
typed at a login screen.

> I changed it after my toddler guessed the old one by mashing the keyboard — now apparently I can't guess it either.

## Run

```sh
python3 main.py
```

This validates the line (single line, 1–140 characters) and writes it to
`/output/entry.txt`. Set `MAKEFUN_OUTPUT_DIR` to write somewhere else:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
```

## Test

```sh
python3 -m unittest -v
```

## License

MIT — see [LICENSE](LICENSE).
