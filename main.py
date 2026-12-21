"""First-to-Pass Even-Square Sum.

Draft: map(int, split) then square the evens. Correct, but it
converts every token, including 1,000-digit odd ones it will
throw away.
Revision (second pass): parity is the last digit, so check the token's final
byte first and only convert evens. Exact Python ints throughout;
the answer fits the default int-to-text limit per the brief.
Negative evens count, zero adds nothing, no evens means 0.
"""

import os


def solve(data: bytes) -> int:
    total = 0
    for tok in data.split():
        if tok[-1:] in b"02468":
            x = int(tok)
            total += x * x
    return total


def main() -> None:
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    name = [n for n in os.listdir(in_dir) if n.endswith(".in")][0]
    with open(os.path.join(in_dir, name), "rb") as fh:
        data = fh.read()
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, name[:-2] + "out"), "w") as fh:
        fh.write(str(solve(data)) + "\n")


if __name__ == "__main__":
    main()
