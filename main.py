"""Best One Line of Python: a one-line Sieve of Eratosthenes.

The entry is a single line of Python that prints every prime below 1000.
It works by set difference: start from all numbers 2..999 and subtract
every multiple of every i in 2..31 (i*i is where each i's new multiples
start, so no work is repeated). No imports, no loops outside the
comprehensions, and the same output on every run.

The program writes that one line, byte for byte, to /output/entry.txt
after proving it runs and prints exactly the primes below 1000, checked
against an independent trial-division computation.
"""

import contextlib
import io
import os

LINE = "print(sorted(set(range(2,1000))-{x for i in range(2,32) for x in range(i*i,1000,i)}))"

LIMIT = 1000


def trial_division_primes(limit: int) -> list:
    primes = []
    for n in range(2, limit):
        if all(n % d for d in range(2, int(n ** 0.5) + 1)):
            primes.append(n)
    return primes


def main() -> None:
    assert "\n" not in LINE, "entry must be a single line"
    assert ";" not in LINE and "import" not in LINE, "entry must be one expression"
    assert 1 <= len(LINE) <= 500, "entry must be 1-500 characters"
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        exec(LINE, {})
    assert eval(buf.getvalue().strip()) == trial_division_primes(LIMIT), (
        "one-liner output mismatch"
    )
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
