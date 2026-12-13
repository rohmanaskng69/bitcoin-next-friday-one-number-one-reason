#!/usr/bin/env python3
"""Bitcoin Next Friday: one number, one reason.

The call: BTC closes Friday Dec 18, 2026 at $49,410. The arithmetic is a
78.6% retrace of the Dec 10-11 flush ($50,432 high to $45,649 low, a
$4,783 range; $45,649 + 0.786 x $4,783 = $49,408, rounded to the print).
The reason it gets there is flow, not leverage: spot ETFs took in $571M
in the week of Dec 7-11, ending six straight outflow weeks, and even
Friday's $197M exit was absorbed above $47,000. Dip demand that size
carries a retrace; it dies below Dec 10's $46,693 low, where the flush
low structure breaks and the flow story is wrong.

Deterministic output, no network, no secrets.
"""

import os

LINE = (
    "BTC Fri Dec 18: $49,410 = $45,649 low + 78.6% of the $4,783 flush, "
    "bought by $571M of ETF inflow ending six outflow weeks; "
    "dead below Dec 10's $46,693 low."
)


def check_gate(line: str) -> None:
    """Gate: UTF-8 text of 1-160 characters, one line, one exact number."""
    assert 1 <= len(line) <= 160, f"line is {len(line)} chars, gate is 1-160"
    assert "\n" not in line, "entry must be a single line"
    assert line.strip(), "entry must not be only whitespace"
    assert "$49,410" in line, "entry must carry its exact call"


def main() -> None:
    check_gate(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE)
    os.chmod(path, 0o644)
    with open(path, encoding="utf-8") as fh:
        written = fh.read()
    assert written == LINE, "entry.txt is not byte-identical to LINE"
    check_gate(written)


if __name__ == "__main__":
    main()
