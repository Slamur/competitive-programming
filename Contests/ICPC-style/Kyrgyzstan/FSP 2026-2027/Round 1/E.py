def solve():
    """
    eq(X)=R
    + and * - eq priority
    no spaces
    """
    left_eq_right = input()

    def get_ans() -> str:
        op_plus, op_mult, op_eq = "+*="
        var_unknown = "X"

        left, right = left_eq_right.split(op_eq)
        right_len = len(right)

        def parse_term(term: str) -> list[tuple[str, str]]:
            multipliers = term.split(op_mult)

            res = []
            for pos, multiplier in enumerate(multipliers):
                operation = op_plus if pos == 0 else op_mult
                res.append((operation, multiplier))

            return res

        tokens = [
            token
            for term in left.split(op_plus)
            for token in parse_term(term)
        ]

        coefficients = [0, 0]
        for operation, value in tokens:
            if op_plus == operation:
                if var_unknown == value:
                    coefficients[1] += 1
                else:
                    coefficients[0] += len(value)

            if op_mult == operation:
                if var_unknown == value:
                    old_coefficients = coefficients

                    coefficients = [0] + coefficients
                    for i in range(len(old_coefficients)):
                        coefficients[i] += old_coefficients[i]
                else:
                    for i in range(len(coefficients)):
                        coefficients[i] *= len(value) + 1

        def calc(x: int) -> int:
            res = 0
            
            x_pow = 1
            for coeff in coefficients:
                res += coeff * x_pow
                x_pow *= x

            return res

        x_len = 1
        while calc(x_len) < right_len:
            x_len += 1

        cur_right = list(right)

        rev_tokens = reversed(tokens)
        for operation, value in rev_tokens:
            if value == var_unknown:
                return "".join(cur_right[-x_len:])

            if op_plus == operation:
                for _ in range(len(value)):
                    cur_right.pop()

            if op_mult == operation:
                multiplier = len(value) + 1
                cur_right = cur_right[::multiplier]

        return "ZZZ"

    ans = get_ans()
    print(ans)

if __name__ == '__main__':
    solve()

