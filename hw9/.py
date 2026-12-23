                "method": method_name,
                "success": False,
                "routed": routed,
                "expanded": total_expanded,
                "failed_net": index + 1,
            }
        routed.append((path, expanded))
        blocked.update(path)
        blocked.difference_update(other_terminals(NETS, index))

    return {
        "method": method_name,
        "success": True,
        "routed": routed,
        "expanded": total_expanded,
    }


def main():
    methods = [
        ("Lee（BFS 水波搜尋）", lee_bfs),
        ("Hadlock（detour 0-1 BFS）", hadlock),
        ("A*（g + 曼哈頓距離）", astar_route),
    ]

    print("=== IC 電路繞線：Lee / Hadlock / A* ===")
    print("原始格點（# = 障礙物）：")
    for row in GRID:
        print(" ".join(row))

    for method_name, function in methods:
        result = route_all(method_name, function)
        print(f"\n--- {method_name} ---")
        if not result["success"]:
            print(f"第 {result['failed_net']} 條 net 無法繞通。")
            continue
        for index, (path, expanded) in enumerate(result["routed"], start=1):
            print(f"Net {index}: 路徑長度 = {len(path) - 1}，開展節點數 = {expanded}")
        print(f"總開展節點數 = {result['expanded']}")
        draw_routes(result["routed"])


if __name__ == "__main__":
    main()
