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
    run_type = read_line()

    r_size = read_int() + int("second" == run_type)
    c_size = 8

    field = [
        read_line()
        for _ in range(r_size)
    ]

    max_d = 3

    def list_xor(values: list[int]) -> int:
        xor = 0
        for value in values:
            xor ^= value
        return xor

    def calc_xor(dr: int, dc: int) -> int:
        positions = [
            (r, c)
            for r in [dr, r_size - 1 - dr]
            for c in [dc, c_size - 1 - dc]
        ]

        values = [
            int(field[r][c])
            for r, c in positions
            if field[r][c] != '?'
        ]

        return list_xor(values)

    def calc_deltas(max_d: int) -> list[tuple[int, int]]:
        return [
            (dr, dc)
            for dr in range(0, max_d)
            for dc in range(0, max_d)
            if dr + dc < max_d
        ] 

    deltas = calc_deltas(max_d)
    
    corner_xors = [
        calc_xor(dr, dc)
        for dr, dc in deltas
    ]

    def encode() -> list[str]:
        corner_xors_str = list(map(str, corner_xors))
        suf_size = c_size - len(corner_xors_str)

        xor_row = ''.join(corner_xors_str) + ('0' * suf_size)

        return field[:max_d] + [xor_row] + field[max_d:]

    def decode() -> list[str]:
        xor_row = field[max_d]

        total_xors = [
            int(cell)
            for cell in xor_row[:len(corner_xors)]
        ]

        missing_cells = [
            corner_xor ^ total_xor
            for corner_xor, total_xor in zip(corner_xors, total_xors)
        ]

        decoded_field = field[:max_d] + field[max_d + 1:]

        def calc_cell(r: int, c: int) -> str:
            if decoded_field[r][c] != '?':
                return decoded_field[r][c]

            dr = min(r, len(decoded_field) - 1 - r)
            dc = min(c, c_size - 1 - c)

            delta_pos = deltas.index((dr, dc))
            return str(missing_cells[delta_pos])

        decoded_field = [
            ''.join(
                calc_cell(r, c)
                for c in range(c_size)
            )
            for r in range(r_size - 1)
        ]

        return decoded_field

    def get_ans() -> list[str]:
        if "first" == run_type:
            return encode()

        if "second" == run_type:
            return decode()

        return []
    
    ans = get_ans()
    print('\n'.join(ans))
 
def solve():
    t = 1
    # t = read_int()
    for _ in range(t):
        solve_test()
 
 
if __name__ == '__main__':
    solve()

