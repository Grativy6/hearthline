"""Compare direct histogram counts, wedge optimization, and three-pile partitions."""

from collections import Counter
from math import comb
from pathlib import Path
import json
import sys

from check_six_place_census import populations


def report(w):
    a, b, e, c, f, d = w
    return (-a-b-e+c, -a-b-e-c-f+d, -a+b)


def run():
    maximum = 250
    # Independent partition count, by adding coins of size 1, then 2, then 3.
    partitions = [1] + [0] * maximum
    for part in (1, 2, 3):
        for n in range(part, maximum + 1):
            partitions[n] += partitions[n - part]
    histograms = 0
    examples = []
    for n, classical in enumerate(partitions):
        def wedge(m):
            return sum(1 + (m-y)//2 for y in range(min(m, n-m)+1))
        cut = (2*n+1)//3
        peak = wedge(cut)
        assert peak == max(wedge(m) for m in range(n+1))
        assert peak == 1+n*(n+6)//12 == classical
        if n <= 30:
            counts = Counter(report(w) for w in populations(n, 6))
            tested = sum(counts.values())
            assert tested == comb(n+5, 5)
            histograms += tested
            word = (cut//2, cut//2, cut%2, n-cut, 0, 0)
            assert max(counts.values()) == counts[report(word)] == peak
            if n in (17,30):
                examples.append(dict(total=n, word=word, signed=report(word), maximum=peak))
        if n <= 64:
            triples = [(a, b, n-a-b) for a in range(n+1)
                       for b in range(a, n-a+1) if b <= n-a-b]
            assert len(triples) == classical
    assert histograms == comb(36, 6)
    return dict(histogram_totals=[0,30], directly_enumerated_histograms=histograms,
                direct_three_pile_totals=[0,64], wedge_and_partition_totals=[0,maximum],
                examples=examples)


if __name__ == "__main__":
    output = json.dumps(run(), indent=2) + "\n"
    if len(sys.argv) == 2:
        Path(sys.argv[1]).write_text(output, encoding="utf8")
    print(output, end="")
