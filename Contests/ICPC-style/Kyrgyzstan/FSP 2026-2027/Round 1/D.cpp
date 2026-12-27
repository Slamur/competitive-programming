#include <bits/stdc++.h>

void solve() {
    int start, max_first_take;
    std::cin >> start >> max_first_take;

    int max_take_increase = (int)(std::sqrt(2 * start) + 10);
    int max_possible_take = max_first_take + max_take_increase;

    using vector_bool = std::vector<bool>;
    std::vector<vector_bool> is_win(max_possible_take + 1, vector_bool(start + 1, false));
    std::vector<vector_bool> used(max_possible_take + 1, vector_bool(start + 1, false));

    std::function<bool(int, int)> calc_win = [&](int cur, int max_take) {
        if (used[max_take][cur]) {
            return bool(is_win[max_take][cur]);
        }

        if (cur == 0) return true; // win

        used[max_take][cur] = true;

        bool win = false;
        for (int take = 1, take_lim = std::min(cur, max_take); take <= take_lim; ++take) {
            win |= !calc_win(cur - take, take + 1);
            if (win) break;
        }

        is_win[max_take][cur] = win;
        return win;
    };

    std::vector<int> win_first_takes;
    for (int first_take = 1; first_take <= max_first_take; ++first_take) {
        if (!calc_win(start - first_take, first_take + 1)) {
            win_first_takes.push_back(first_take);
        }
    }

    if (win_first_takes.empty()) {
        win_first_takes.push_back(0);
    }

    for (auto& win_first_take : win_first_takes) {
        std::cout << win_first_take << "\n";
    }
}

int main() {
    std::ios::sync_with_stdio(false);
    std::cin.tie(nullptr);

    solve();

    return 0;
}
