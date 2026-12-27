def solve():
    """
    Sigma(a**b) - sum of divisors
    Mod 46021 (prime)
    """
    mod = 46021

    a = int(input())
    b = int(input())

    def factor(x: int) -> list[tuple[int, int]]:
        res = []

        for d in range(2, x + 1):
            if d * d > x:
                break

            if x % d:
                continue

            exp = 0
            while not x % d:
                x //= d
                exp += 1

            res.append((d, exp))

        if x > 1:
            res.append((x, 1))

        return res

    def geometric_sum(base: int, exp: int) -> int:
        if exp == 0:
            return 1

        res = 0
        if exp & 1:
            # odd
            half = (exp >> 1)
            res = geometric_sum(base, half) * (1 + pow(base, half + 1, mod))
        else:
            # even
            res = geometric_sum(base, exp - 1) + pow(base, exp, mod)

        res %= mod
        return res

    def get_ans():
        prime_pows = factor(a)

        res = 1
        for prime, exp in prime_pows:
            res *= geometric_sum(prime, exp * b)
            res %= mod

        return res

    ans = get_ans()
    print(ans)


if __name__ == '__main__':
    solve()

