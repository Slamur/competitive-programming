from collections.abc import Iterator
 
 
def read_line() -> str:
    return input()
 
 
def read_int() -> int:
    return int(read_line())
 
 
def read_tokens() -> list[str]:
    return input().split()
 
 
def read_ints() -> Iterator[int]:
    return map(int, read_tokens())


def solve_test():
    a_cnt, b_cnt = read_ints()

    a_inp = list(read_ints())
    b_inp = list(read_ints())

    def get_ans() -> int:
        a = [v + 1 for v in a_inp]
        b = [v + 1 for v in b_inp]

        pa = [0] * (a_cnt + 1)
        for i, v in enumerate(a):
            pa[i + 1] = pa[i] + v

        pb = [0] * (b_cnt + 1)
        for j, v in enumerate(b):
            pb[j + 1] = pb[j] + v

        inf = 10**18

        dp = [inf] * (b_cnt + 2)
        dpA = [inf] * (b_cnt + 2)
        dpB = [inf] * (b_cnt + 2)

        # i = a_cnt
        dp[b_cnt] = 0
        dpB[b_cnt] = dp[b_cnt] + b[-1] * pa[a_cnt]

        for i in range(a_cnt - 1, -1, -1):

            # dpA[i + 1]
            for j in range(b_cnt, -1, -1):
                dpA[j] = min(dpA[j + 1], dp[j] + a[i] * pb[j])

            dp[b_cnt] = inf

            for j in range(b_cnt - 1, -1, -1):
                # dp[i][j] = min(dpA[i + 1][j + 1] - a[i] * pb[j], dpB[i + 1][j + 1] - pa[i] * b[j])
                res = inf

                res = min(res, dpA[j + 1] - a[i] * pb[j])
                res = min(res, dpB[j + 1] - pa[i] * b[j])

                dp[j] = res

                # dpB[i]
                dpB[j + 1] = min(dpB[j + 1], dp[j + 1] + b[j] * pa[i])


        return dp[0]

    ans = get_ans()
    print(ans)
 
def solve():
    t = 1
    t = read_int()
    for _ in range(t):
        solve_test()
 
 
if __name__ == '__main__':
    solve()
