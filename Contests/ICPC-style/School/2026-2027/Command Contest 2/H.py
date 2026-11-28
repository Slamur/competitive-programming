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
    n, mod = read_ints()

    def get_ans() -> list[int]:
        inf = 2**32 - 1

        if n == 1:
            return [inf]

        if 2 * mod + 1 <= inf:
            return [2 * mod + 1] * n

        if mod + 2 <= inf:
            return [mod + 2] + [mod + 1] * (n - 1)

        return [mod - 3] + [mod - 1] * (n - 1)

    ans = get_ans()

    # def calc() -> tuple[int, int]:
    #     cnt_mod = 0
    #     cnt_sub = 0

    #     value = 1
    #     for el in ans:
    #         value *= el
    #         if value >= 2 * mod:
    #             cnt_mod += 1
    #             value %= mod
    #         elif value >= mod:
    #             cnt_sub += 1
    #             value -= mod

    #     return cnt_mod, cnt_sub

    # print(calc())

    print(*ans)
 
def solve():
    t = 1
    # t = read_int()
    for _ in range(t):
        solve_test()
 
 
if __name__ == '__main__':
    solve()
