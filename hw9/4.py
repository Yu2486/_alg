                new_f = new_g + heuristic(nxt, goal)
                heapq.heappush(frontier, (new_f, new_g, nxt))

    return None, expanded


def bfs_distance(start=NPC, goal=PLAYER):
    """用 BFS 當對照組，計算同一張地圖的最短距離及開展數。"""
    queue = deque([start])
    distance = {start: 0}
    expanded = 0
    while queue:
        current = queue.popleft()
        expanded += 1
        if current == goal:
            return distance[current], expanded
        for nxt in get_neighbors(current):
            if nxt not in distance:
                distance[nxt] = distance[current] + 1
                queue.append(nxt)
    return None, expanded


def print_map(path=None):
    board = [list(row) for row in GAME_MAP]
    for row, col in path or []:
        if board[row][col] == ".":
            board[row][col] = "*"
    for row in board:
        print("".join(row))


if __name__ == "__main__":
    print("=== NPC 搜尋玩家：A* ===")
    print("地圖：# 是牆，N 是 NPC，P 是玩家")
    print_map()
    path, expanded = astar()
    if path:
        print(f"\nA* 找到路徑，最短距離 = {len(path) - 1} 步，開展 {expanded} 個節點")
        print_map(path)
        distance, bfs_expanded = bfs_distance()
        print(f"BFS 對照：最短距離 = {distance} 步，開展 {bfs_expanded} 個節點")
    else:
        print("NPC 無法到達玩家的位置。")
