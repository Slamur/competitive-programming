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
    n, m = read_ints()

    def is_first_winner() -> bool:
        if min(n, m) == 1:
            return max(n, m) > 1

        if min(n, m) == 2:
            return max(n, m) != 3

        # min(n, m) == 3
        return True

    first_is_winner = is_first_winner()

    ans = "Leon" if first_is_winner else "Ada"
    print(ans)
 
def solve():
    t = 1
    # t = read_int()
    for _ in range(t):
        solve_test()
 
 
if __name__ == '__main__':
    solve()
