from math import isqrt


def bsgs(g, h, p, bound):
    """Baby-step giant-step: find the smallest x in [0, bound] with g^x = h mod p."""
    m = isqrt(bound) + 1

    baby = {}
    cur = 1
    for j in range(m):
        baby.setdefault(cur, j)
        cur = cur * g % p

    # h * (g^(-m))^i = g^j  =>  x = i*m + j
    giant_factor = pow(pow(g, m, p), -1, p)
    cur = h
    ans = None
    for i in range(m + 1):
        j = baby.get(cur)
        if j is not None:
            x = i * m + j
            if x <= bound and (ans is None or x < ans):
                ans = x
        cur = cur * giant_factor % p
    return ans


def multiplicative_order(g, p, order_factors):
    """Compute ord_p(g), where order_factors is the factorization of p-1."""
    order = p - 1
    for q in sorted(set(order_factors)):
        while order % q == 0 and pow(g, order // q, p) == 1:
            order //= q
    return order


def solve_first_two():
    p = 39859248359303
    y = 324987538
    z = 3498594389434

    # p - 1 = 2 * 19929624179651, and 19929624179651 is prime.
    order = multiplicative_order(y, p, [2, 19929624179651])
    x1 = bsgs(y, z, p, order)
    x2 = x1 + order

    print("第1题最小正整数 x =", x1)
    print("验证:", pow(y, x1, p) == z)
    print("ord_p(y) =", order)
    print("第2题第二小正整数 x =", x2)
    print("验证:", pow(y, x2, p) == z)


def solve_third():
    p = 9576078408560630297056227348601196655080447741673219512924111
    y = 173111254804046301125
    z = 5643854662979983142019309535957508288314200933032836335006537

    # 这一题的群阶很大，但题目设置的 x 较小；逐步扩大上界搜索。
    for bound in (10**6, 10**8, 10**10):
        x = bsgs(y, z, p, bound)
        if x is not None and x > 0:
            print("第3题最小正整数 x =", x)
            print("搜索上界 =", bound)
            print("验证:", pow(y, x, p) == z)
            return
    raise ValueError("没有在给定上界内找到解，请继续扩大 bound")


if __name__ == "__main__":
    solve_first_two()
    solve_third()
