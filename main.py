"""Your Wallet's One-Line Yelp Review of Your Spending.

A tired wallet rates its owner: an impulse mini printer, pricey paper,
and a cat who now has more portraits than the wallet has cash.
"""

import os

LINE = (
    "★★★☆☆ $38 mini printer, $24 paper, bought at 1:12 a.m. "
    "I now carry 17 portraits of his cat and $3. "
    "The cat has a portfolio. I have the receipt and no say."
)


def main():
    assert 1 <= len(LINE) <= 199, len(LINE)
    out_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE)
    print(path, len(LINE))


if __name__ == "__main__":
    main()
