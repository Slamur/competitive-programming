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
    r_size, c_size = read_ints()
    field = [
        read_line()
        for _ in range(r_size)
    ]

    CIRCLE, RECTANGLE, TRIANGLE, STAR = [
        'Circle',
        'Rectangle',
        'Triangle',
        'Star',
    ]

    def get_ans() -> str:
        wall = '#'

        rows = [
            r 
            for r in range(r_size) 
            if any(cell == wall for cell in field[r])
        ]

        cols = [
            c
            for c in range(c_size)
            if any(row[c] == wall for row in field)
        ]

        min_r, max_r = min(rows), max(rows)
        min_c, max_c = min(cols), max(cols)

        corners = [
            (r, c)
            for r in [min_r, max_r]
            for c in [min_c, max_c]
        ]

        corner_cnt = sum(
            int(field[r][c] == wall)
            for r, c in corners
        )

        if corner_cnt == 4:
            return RECTANGLE

        if corner_cnt == 3:
            return TRIANGLE

        if sum(
            int(cell == wall)
            for cell in field[min_r]
        ) == 1:
            return STAR

        return CIRCLE
    
    ans = get_ans()
    print(ans)
 
def solve():
    t = 1
    # t = read_int()
    for _ in range(t):
        solve_test()
 
 
if __name__ == '__main__':
    solve()
