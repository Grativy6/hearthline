"""Lift every left inverse of the column (1+n, n) from mod n to mod n²."""
import json


def dot(row, column):
    return sum(a * b for a, b in zip(row, column))


def normalize(row, column, modulus):
    square = modulus * modulus
    pairing = dot(row, column) % square
    assert pairing % modulus == 1
    inverse = pow(pairing, -1, square)
    corrected = tuple(inverse * value % square for value in row)
    assert dot(corrected, column) % square == 1
    assert all((a - b) % modulus == 0 for a, b in zip(corrected, row))
    return corrected


def check(modulus):
    square = modulus * modulus
    column = (1 + modulus, modulus)
    trials = exact = 0
    for scratch in range(modulus):
        # The original row modulo n is (1, scratch).
        candidates = [(a, b) for a in range(1, square, modulus)
                      for b in range(scratch, square, modulus)]
        actual = {row for row in candidates if dot(row, column) % square == 1}
        corrected = {normalize(row, column, modulus) for row in candidates}
        assert corrected == actual and len(actual) == modulus
        trials += len(candidates)
        exact += len(actual)
    return {"modulus": modulus, "candidate_rows": trials, "distinct_exact_rows": exact,
            "exact_rows_per_prescribed_scratch": modulus}


if __name__ == "__main__":
    result = [check(n) for n in (2, 4, 17)]
    row = normalize((1, 5), (18, 17), 17)
    assert row == (188, 73) and dot(row, (18, 17)) == 4625
    print(json.dumps({"checks": result, "example": {"original": [1, 5], "column": [18, 17],
          "corrected": row, "ordinary_dot_product": 4625, "modulus": 289}}, indent=2))
