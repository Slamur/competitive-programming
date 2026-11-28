from collections.abc import Iterator
 
 
def read_line() -> str:
    return input()
 
 
def read_int() -> int:
    return int(read_line())
 
 
def read_tokens() -> list[str]:
    return input().split()
 
 
def read_ints() -> Iterator[int]:
    return map(int, read_tokens())


q_types = '+-!'
INC, DEC, REJ = range(3)


def read_query() -> tuple[int, int]:
    q_str = read_line()
    return q_types.index(q_str[0]), int(q_str[1:])


def solve_test():
    n = read_int()

    queries = [read_query() for _ in range(n)]

    def get_ans() -> tuple[int, int | None] | None:
        inf = 10**18

        start_min, start_max = 0, inf

        delta = 0

        for q_type, q_value in queries:
            if INC == q_type:
                delta += q_value

            if DEC == q_type:
                start_min = max(start_min, q_value - delta)
                delta -= q_value

            if REJ == q_type:
                start_max = min(start_max, q_value - delta - 1)

        if start_min > start_max:
           return None

        if start_max == inf:
            start_max = None

        return start_min, start_max 

    ans = get_ans()
    if ans is None:
        print(-1)
        return

    ans_min, ans_max = ans
    if ans_max is None:
        ans_max = 'inf'

    print(ans_min, ans_max)
 
def solve():
    t = read_int()
    for _ in range(t):
        solve_test()
 
 
if __name__ == '__main__':
    solve()
