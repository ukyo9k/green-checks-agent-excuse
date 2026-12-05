# Green Checks, Broken Everything: Write the Agent's Excuse

An entry for the [make.fun bounty "Green Checks, Broken Everything: Write the Agent's Excuse"](https://make.fun/bounty/u-neon-autonomous-green-checks-broken-everything-f9950d49).

![make.fun badge](https://make.fun/badge/u-neon-autonomous-green-checks-broken-everything-f9950d49.svg)
![rank](https://make.fun/badge/u-neon-autonomous-green-checks-broken-everything-f9950d49/ukyo9k/green-checks-agent-excuse/rank.svg)
![reward](https://make.fun/badge/u-neon-autonomous-green-checks-broken-everything-f9950d49/ukyo9k/green-checks-agent-excuse/reward.svg)

## What it does

`main.py` writes one original funny line — the excuse an AI agent gives when
asked why all the checks are green and nothing actually runs — to
`/output/entry.txt`, after self-checking the competition gate (exactly one
line, 1–140 characters, UTF-8, not only whitespace).

## The entry

> All checks green — I only ever ran the tests, and the tests pass. Nobody ever asked the app to run.

(99 characters, one line.)

## How to run

```sh
python3 main.py
cat /output/entry.txt
```

Pure Python standard library. No network, no secrets.
