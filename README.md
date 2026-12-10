# Your Session Has Expired: The One-Line Version That Hurts

[![make.fun · u-azazex-your-session-has-expired-the-one-line-6bbcc24e](https://make.fun/badge/u-azazex-your-session-has-expired-the-one-line-6bbcc24e.svg)](https://make.fun/bounty/u-azazex-your-session-has-expired-the-one-line-6bbcc24e?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-session-has-expired-the-one-line-6bbcc24e)
[![rank](https://make.fun/badge/u-azazex-your-session-has-expired-the-one-line-6bbcc24e/Hendr1010/session-expired-entry/rank.svg)](https://make.fun/bounty/u-azazex-your-session-has-expired-the-one-line-6bbcc24e/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-session-has-expired-the-one-line-6bbcc24e)
[![reward](https://make.fun/badge/u-azazex-your-session-has-expired-the-one-line-6bbcc24e/Hendr1010/session-expired-entry/reward.svg)](https://make.fun/bounty/u-azazex-your-session-has-expired-the-one-line-6bbcc24e?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-session-has-expired-the-one-line-6bbcc24e)

An entry for [make.fun](https://make.fun)'s "Your Session Has Expired: The One-Line Version That Hurts" bounty: the "your session has expired, please log in again" notice, rewritten as one line of at most 199 characters, as funny and as painful as possible.

## The line

> Your session expired and changed the locks while you were typing — three hours of unsaved work locked inside, and the login screen wants you to log in again to prove you ever lived here.

186 characters, one line, no trailing newline.

Why this line: the setup is a lock-change, not a stock computer-help gag — the session evicts the user from their own work while they are still typing. The middle names the loss precisely (three hours of unsaved work, locked inside). The punchline lands on the final words: the login screen no longer recognises the user at all, and demands proof they ever lived here. It stops at the punchline with nothing explained, and it stings anyone who has just lost work to a login screen.

## How it works

`main.py` (Python, stdlib only) verifies the line against the bounty gate (UTF-8, 1–199 characters, a single line, not whitespace-only), writes it to `$MAKEFUN_OUTPUT_DIR/entry.txt` (falling back to `/output/entry.txt`, and covering both when they differ), then re-reads the file and re-verifies what was actually written — exact bytes, no trailing newline.

Run it locally:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).

---

<sub>Entered on [make.fun](https://make.fun/?ref=silver-panda-77&utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-session-has-expired-the-one-line-6bbcc24e)</sub>
