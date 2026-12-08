#!/usr/bin/env python3
"""Remake entry: writes a reusable one-shot TypeScript prompt formula."""

import os

FORMULA = (
    "ROLE: senior TS engineer shipping [APP] on [STACK]; acceptance=[CRITERIA]. "
    "Restate spec+assumptions/edge cases; build in one pass—no questions/TODOs/placeholders.\n"
    "CONTRACT: strict+noUncheckedIndexedAccess; zero any/as/@ts-ignore/!/eslint-disable. "
    "Parse external input at boundaries (schema->typed); states=discriminated unions, "
    "failures=Result<T,E>; never throw across layers, swallow errors, invent fallbacks. "
    "Pure modules, no dead code.\n"
    "BUILD [FEATURES] end-to-end: empty/loading/error states, validation, a11y. "
    "Tests unit+integration: happy path, boundaries, invalid input, recovery; never snapshot-only.\n"
    "GATE loop until green—fix root causes, never weaken checks: tsc --noEmit, "
    "lint --max-warnings=0, test, build. Review diff: type holes, races/unhandled promises, "
    "injection/XSS/secrets.\n"
    "PROOF: criterion->evidence table (commands+results, test names), assumptions, risks. "
    "Red gate=BLOCKED+error; never claim shipped.\n"
    "VARIANTS: [MODE=mvp|prod] [RIGOR=standard|paranoid:+property/fuzz]."
)


def main() -> None:
    assert FORMULA.strip() and len(FORMULA) <= 1000, len(FORMULA)
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(FORMULA)
    print(f"wrote entry.txt ({len(FORMULA)} characters)")


if __name__ == "__main__":
    main()
