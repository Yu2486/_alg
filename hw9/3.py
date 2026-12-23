
    def has_conflict(row, col):
        for old_row, old_col in enumerate(queens):
            if old_col == col:
                return True  # 同一欄
            if abs(old_row - row) == abs(old_col - col):
                return True  # 同一條對角線
        return False

    def dfs(row):
        nonlocal tested_positions
        if row == n:
            solutions.append(queens[:])
            return

        for col in range(n):
            tested_positions += 1
            if has_conflict(row, col):
                continue  # 剪枝：不合法的位置不再往下搜尋
            queens.append(col)
            dfs(row + 1)
            queens.pop()  # 回溯：撤銷上一個選擇

    dfs(0)
    return solutions, tested_positions


def print_board(solution):
    for row in range(len(solution)):
        cells = ["." for _ in solution]
        cells[solution[row]] = "Q"
        print("  " + " ".join(cells))


if __name__ == "__main__":
    print("=== 八皇后：DFS + 回溯 + 剪枝 ===")
    solutions, tested = solve_n_queens()
    print(f"找到 {len(solutions)} 組解（八皇后標準解數為 92）")
    print(f"測試位置數：{tested}\n")
    for index, solution in enumerate(solutions[:3], start=1):
        print(f"第 {index} 組解，欄位序列 = {solution}")
        print_board(solution)
        print()
    print("只顯示前三組棋盤；程式已計算全部解。")
