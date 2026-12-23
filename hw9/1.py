        visited_count += 1

        if (row, col) == GOAL:
            return True

        for dr, dc in DIRECTIONS:
            nr, nc = row + dr, col + dc
            if (
                0 <= nr < ROWS
                and 0 <= nc < COLS
                and MAZE[nr][nc] != "#"
                and (nr, nc) not in visited
            ):
                if dfs(nr, nc):
                    return True

        path.pop()  # 走到死路，撤銷這一步並回到上一格
        return False

    if dfs(*START):
        return path[:], visited_count
    return None, visited_count


def print_maze(path=None):
    board = [list(row) for row in MAZE]
    for row, col in path or []:
        if board[row][col] == ".":
            board[row][col] = "*"
    for row in board:
        print("".join(row))


if __name__ == "__main__":
    print("=== 老鼠走迷宮：DFS + 回溯 ===")
    print("原始迷宮：")
    print_maze()
    route, count = dfs_maze()
    if route:
        print(f"\n找到一條路徑，路徑格數：{len(route)}，搜尋造訪格數：{count}")
        print_maze(route)
        print("路徑座標：", " -> ".join(map(str, route)))
    else:
        print("找不到通往出口的路徑。")
