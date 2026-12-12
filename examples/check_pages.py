"""Reproduce the pagination example locally with Python 3. No AGY login needed."""


def original(n):
    return n // 10 + 1


def revised(n):
    return (n + 9) // 10


def expected(n):
    return len(range(0, n, 10))


if __name__ == "__main__":
    print("记录数   原公式   修正后   预期页数")
    for n in [0, 1, 9, 10, 11, 20]:
        print(f"{n:>5}    {original(n):>4}     {revised(n):>4}     {expected(n):>4}")
    inputs = range(10_001)
    failures = [n for n in inputs if revised(n) != expected(n)]
    if failures:
        raise SystemExit(f"未通过，首个反例为 n={failures[0]}")
    print(f"\n修正后通过 {len(inputs):,} 组测试（0 至 {inputs[-1]:,}）")
