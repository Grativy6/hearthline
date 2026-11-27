"""Directly count the two integer rows and compare the two clamped counts with prefix parity."""
from itertools import product
import json

def count(rows, cutoff):
    return sum(v > cutoff for v in rows)

def check():
    checks = closed_changes = reflection_failures_without_shift = padded_checks = 0
    for n, c in product(range(33), range(-25, 26)):
        longer = [c + n - 2 * j for j in range(n + 1)]
        shorter = [c + n - 1 - 2 * j for j in range(n)]
        def delta(x):
            return count(longer, x) - count(shorter, x)
        for x in range(c - n - 3, c + n + 4):
            L = count(longer, x)
            S = count(shorter, x)
            assert L == max(0, min(n + 1, (c + n + 1 - x) // 2))
            assert S == max(0, min(n, (c + n - x) // 2))
            prefix = max(0, min(2 * n + 1, c + n - x))
            assert L + S == prefix and L - S == prefix % 2
            assert delta(2 * c - x - 1) + delta(x) == 1
            reflection_failures_without_shift += delta(2 * c - x) + delta(x) != 1
            closed_changes += L - S != delta(x - 1)
            for lower_pad, upper_pad in product((0, 1, 3), repeat=2):
                low, high = c - n - lower_pad, c + n + upper_pad
                assert int(x < low) <= L - S <= int(x < high)
                padded_checks += 1
            checks += 1
    return dict(center_range=[-25,25], shorter_lengths=[0,32], cutoffs="c-n-3 through c+n+3 inclusive",
                strict_cases=checks, padded_bound_cases=padded_checks,
                weak_instead_of_strict_disagreements=closed_changes,
                reflection_without_minus_one_disagreements=reflection_failures_without_shift)

if __name__ == "__main__":
    print(json.dumps(check(), indent=2))
