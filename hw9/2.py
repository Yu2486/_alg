    """回傳最短狀態路徑與搜尋狀態數。"""
    queue = deque([start])
    parent = {start: None}  # 同時作為 visited，避免重複加入狀態
    expanded = 0

    while queue:
        current = queue.popleft()
        expanded += 1
        if current == goal:
            path = []
            state = goal
            while state is not None:
                path.append(state)
                state = parent[state]
            return path[::-1], expanded

        for nxt in get_next_states(current):
            if nxt not in parent:
                parent[nxt] = current
                queue.append(nxt)

    return None, expanded


def describe_move(previous, current):
    changed = [i for i in range(1, 4) if previous[i] != current[i]]
    side = "右岸" if current[0] == 1 else "左岸"
    if changed:
        cargo = "帶著" + "和".join(NAMES[i] for i in changed)
    else:
        cargo = "單獨"
    return f"農夫{cargo}過河到{side}，新狀態 = {current}"


if __name__ == "__main__":
    print("=== 狼羊甘藍菜過河：BFS ===")
    print("起點 (農夫, 狼, 羊, 菜) = (0, 0, 0, 0)，全部在左岸")
    path, expanded = bfs()
    if path:
        print(f"最少渡河次數：{len(path) - 1}，搜尋取出的狀態數：{expanded}")
        for previous, current in zip(path, path[1:]):
            print("  " + describe_move(previous, current))
    else:
        print("找不到合法解。")
