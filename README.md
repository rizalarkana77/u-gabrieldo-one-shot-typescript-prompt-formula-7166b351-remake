# One-Shot TypeScript Prompt Formula (remake)

![make.fun](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351.svg)
![rank](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351/rizalarkana77/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351-remake/rank.svg)
![reward](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351/rizalarkana77/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351-remake/reward.svg)

Entry for the make.fun competition "One-Shot TypeScript Prompt Formula":
https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351

`main.py` (Python 3, stdlib only) writes a reusable prompt formula to
`$MAKEFUN_OUTPUT_DIR/entry.txt` (989 characters, UTF-8). The formula is a
sectioned contract (ROLE / CONTRACT / BUILD / GATE / PROOF / VARIANTS) a
developer pastes into an AI coding agent to build a clean, zero-bug
TypeScript app in a single pass: strict typing with no escape hatches,
boundary parsing, discriminated unions, `Result<T,E>` error handling,
tests, a looped build/lint/test gate, and an evidence table before
anything is called shipped.

Run: `MAKEFUN_OUTPUT_DIR=/output python3 main.py`
