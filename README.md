# Funniest CAPTCHA One-Liner

Entry for the [make.fun](https://make.fun/bounty/u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15) bounty "Funniest CAPTCHA One-Liner".

## What it does

`main.py` writes a single line — at most 200 characters — that a CAPTCHA
challenge says to the human trying to prove they are not a robot, to
`/output/entry.txt`. The joke is in the machine's own voice: suspicious,
faintly smug about its tiny bit of power, and politely demanding proof.

## How to run

```sh
python3 main.py
```

## Output

`/output/entry.txt` — one line, 128 characters:

> You clicked 'I'm not a robot' so fast that only a robot would believe you. Please select all the crosswalks to make it up to me.

The program is deterministic: every run writes the exact same bytes.
The output file is world-readable (mode `0644`).
