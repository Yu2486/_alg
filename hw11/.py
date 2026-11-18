    return SeparableSum([lambda x: x * x for _ in range(n)])


def exact_sum_squares_integral_unit_cube(n):
    """[0,1]^n 上平方和函數的精確積分為 n/3。"""
    return n / 3.0


# ============================================================
# 主程式：六個作業要求的測試
# ============================================================

def main():
    print("=" * 68)
    print("第 11 週習題：數值微積分與蒙地卡羅法")
    print("AI 使用聲明：本程式由 ChatGPT 協助產生初稿，並經執行測試。")
    print("=" * 68)

    # 題目 1：單變數數值微分與積分
    print("\n【題目 1】單變數數值微分與積分")
    f1 = lambda x: x ** 2
    x = 2.0
    numerical_d = derivative(f1, x)
    numerical_i = integral_simpson(f1, 0.0, 1.0, steps=1000)
    print(f"f(x)=x^2，f'({x}) 數值結果 = {numerical_d:.10f}（精確值 4）")
    print(f"積分 ∫[0,1] x^2 dx = {numerical_i:.10f}（精確值 1/3）")
    assert abs(numerical_d - 4.0) < 1e-6
    assert abs(numerical_i - 1.0 / 3.0) < 1e-10

    # 題目 2：單變數蒙地卡羅積分
    print("\n【題目 2】單變數蒙地卡羅積分")
    mc_1d = monte_carlo_integral_1d(
        f1, 0.0, 1.0, samples=200000, seed=11
    )
    print(f"蒙地卡羅 ∫[0,1] x^2 dx = {mc_1d:.8f}（精確值 1/3）")
    print(f"絕對誤差 = {abs(mc_1d - 1.0/3.0):.8f}")
    assert abs(mc_1d - 1.0 / 3.0) < 0.01

    # 題目 3：n 變數梯度與數值積分
    print("\n【題目 3】n 變數數值微分（梯度）與積分")
    point = [1.0, 2.0, 3.0]
    grad = gradient(sum_of_squares, point)
    print("f(x1,x2,x3)=x1^2+x2^2+x3^2")
    print("位置 =", point)
    print("數值梯度 =", [round(v, 6) for v in grad], "（精確值 [2,4,6]）")
    assert all(abs(grad[i] - [2, 4, 6][i]) < 1e-5 for i in range(3))

    f_product_2d = lambda p: p[0] * p[1]
    grid_2d = integral(f_product_2d, [0.0, 0.0], [1.0, 1.0], steps=300)
    print(f"一般 2D 函數 f(x,y)=xy 的黎曼積分 = {grid_2d:.8f}（精確值 0.25）")
    assert abs(grid_2d - 0.25) < 1e-5

    # 題目 5：n 維黎曼積分，1、2、5、100 維
    print("\n【題目 5】n 維黎曼積分 integral(f, low, high)")
    print("f(x)=x1^2+...+xn^2，積分範圍 [0,1]^n")
    riemann_results = {}
    for n in [1, 2, 5, 100]:
        f_n = make_sum_of_squares(n)
        low = [0.0] * n
        high = [1.0] * n
        start = time.perf_counter()
        estimate = integral(f_n, low, high, steps=5000)
        elapsed = time.perf_counter() - start
        exact = exact_sum_squares_integral_unit_cube(n)
        error = abs(estimate - exact)
        riemann_results[n] = estimate
        print(
            f"{n:3d} 維：估計值={estimate:.8f}, 精確值={exact:.8f}, "
            f"誤差={error:.3e}, 時間={elapsed:.6f} 秒"
        )
        assert error < 1e-5

    # 題目 6：n 維蒙地卡羅積分，1、2、5、100 維
    print("\n【題目 6】n 維蒙地卡羅積分 integral_mc(f, low, high)")
    print("f(x)=x1^2+...+xn^2，積分範圍 [0,1]^n")
    mc_results = {}
    for n in [1, 2, 5, 100]:
        f_n = make_sum_of_squares(n)
        low = [0.0] * n
        high = [1.0] * n
        start = time.perf_counter()
        estimate = integral_mc(
            f_n, low, high, samples=100000, seed=100 + n
        )
        elapsed = time.perf_counter() - start
        exact = exact_sum_squares_integral_unit_cube(n)
        error = abs(estimate - exact)
        mc_results[n] = estimate
        print(
            f"{n:3d} 維：估計值={estimate:.8f}, 精確值={exact:.8f}, "
            f"誤差={error:.6f}, 時間={elapsed:.6f} 秒"
        )
        tolerance = max(0.02, exact * 0.02)
        assert error < tolerance

    print("\n【結果比較】")
    print("維度 | 黎曼積分 | 蒙地卡羅積分 | 精確答案")
    for n in [1, 2, 5, 100]:
        print(
            f"{n:3d}  | {riemann_results[n]:.8f} | "
            f"{mc_results[n]:.8f} | {n/3:.8f}"
        )

    print("\n所有測試都通過！")


if __name__ == "__main__":
    main()
