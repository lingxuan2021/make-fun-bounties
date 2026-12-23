def solve(n: int) -> int:
    """Return the sum of squares of every even number from 1 to n inclusive."""
    if n < 2:
        return 0
    m = n // 2
    # sum_{k=1..m} (2k)^2 = 4 * m(m+1)(2m+1)/6, exact integer arithmetic
    return 4 * m * (m + 1) * (2 * m + 1) // 6
