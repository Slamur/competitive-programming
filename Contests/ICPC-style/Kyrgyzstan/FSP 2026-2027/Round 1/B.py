def calc_s(max_k: int, base: int = 10) -> list[int]:
    """
    Sum of digits [0..10**k - 1]
    """

    ans = [0] * (max_k + 1)
    ans[1] = sum(range(base))

    for i in range(2, max_k + 1):
        ans[i] = ans[i - 1] * base + ans[1] * 10**(i - 1)

    return ans


s_sums = calc_s(max_k=10)


def calc(n: int) -> int:
    """
    Sum of digits on [0; n]
    """

    res = 0

    n_str = str(n)
    for i, d_str in enumerate(n_str):
        """
        234

        (0 + 1) * 100 + calc(99) * 10 + 2 * (34 + 1)
        (0 + 1 + 2) * 10 + calc(9) * 10 + 3 * (4 + 1)
        (0 + 1 + 2 + 3) * 1 + calc(0) * 10 + 4 * (0 + 1)
        """

        d = int(d_str)

        pos = len(n_str) - i
        res += sum(range(d)) * 10**(pos - 1) + s_sums[pos - 1] * d

        suff_str = n_str[i + 1:]
        suff = int(suff_str) if suff_str else 0
        res += d * (suff + 1)

    return res

def solve():
    a, b = map(int, input().split())
    ans = calc(b) - calc(a - 1)
    print(ans)


if __name__ == '__main__':
    solve()
