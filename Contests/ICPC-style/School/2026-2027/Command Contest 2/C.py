from collections.abc import Iterator
 
 
def read_line() -> str:
    return input()
 
 
def read_int() -> int:
    return int(read_line())
 
 
def read_tokens() -> list[str]:
    return input().split()
 
 
def read_ints() -> Iterator[int]:
    return map(int, read_tokens())


class WindowMin:

    def __init__(self):
        from collections import deque
        self._queue = deque()

    def add(self, value: int, index: int):
        entry = (value, index)
        while self._queue and self._queue[-1] > entry:
            self._queue.pop()
        self._queue.append(entry)

    def popleft(self, index: int):
        if self._queue and self._queue[0][1] == index:
            self._queue.popleft()

    def min(self) -> int:
        return self._queue[0][0]

    def empty(self) -> bool:
        return not self._queue

def solve_test():
    n, max_x_sum = read_ints()

    types_cnt = 3
    xy = [
        tuple(read_ints())
        for _ in range(types_cnt * n)
    ]

    def get_ans() -> int | None:
        inf = 10**18
        ans = inf

        events = [
            (y, x, i // n)
            for i, (x, y) in enumerate(xy)
        ]

        events.sort()

        window_mins = [WindowMin() for _ in range(types_cnt)]

        def good() -> bool:
            if any(window_min.empty() for window_min in window_mins):
                return False

            if sum(window_min.min() for window_min in window_mins) > max_x_sum:
                return False

            return True

        def add(index: int, y: int, x: int, xy_type: int):
            window_mins[xy_type].add(x, index)

        def remove(index: int, xy_type: int):
            window_mins[xy_type].popleft(index)

        # [left; right] is first good
        right = -1
        for left, (left_y, left_x, left_type) in enumerate(events):
            while right + 1 < len(events) and not good():
                right += 1
                add(right, *events[right])
                
            if good():
                right_y = events[right][0]
                ans = min(ans, right_y - left_y)

            remove(left, left_type)

        if ans == inf:
            ans = None

        return ans

    ans = get_ans()
    if ans is None:
        print(-1)
        return

    print(ans)
 
def solve():
    t = 1
    # t = read_int()
    for _ in range(t):
        solve_test()
 
 
if __name__ == '__main__':
    solve()
