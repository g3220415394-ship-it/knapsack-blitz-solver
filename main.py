"""Exact 0/1 knapsack solver for the make.fun Knapsack Blitz bounty.

Reads the batch from /input/<id>.in, writes answers to /output/<id>.out.
Python 3.13, standard library only. Picks the cheapest exact method per
case: all-fit sum, DP over capacity, DP over value, or meet-in-the-middle,
with a Pareto-frontier fallback. Every case in the bounty meets at least
one of the four bounds the rules guarantee.
"""

import os
from bisect import bisect_right

INF = float("inf")


def dp_capacity(items, W):
    """0/1 DP over capacity. Cost ~ n * W cell updates."""
    dp = [0] * (W + 1)
    for w, v in items:
        # descending: each item used at most once
        for c in range(W, w - 1, -1):
            nv = dp[c - w] + v
            if nv > dp[c]:
                dp[c] = nv
    return dp[W]


def dp_value_capped(items, total_v, W):
    """DP over value, returning the largest value whose min weight <= W."""
    big = 10 ** 30
    dp = [big] * (total_v + 1)
    dp[0] = 0
    for w, v in items:
        for x in range(total_v, v - 1, -1):
            nw = dp[x - v] + w
            if nw < dp[x]:
                dp[x] = nw
    best = 0
    for x in range(total_v, -1, -1):
        if dp[x] <= W:
            best = x
            break
    return best


def _pareto_half(items, W):
    """All nondominated (weight, value) pairs of subsets of items."""
    pairs = [(0, 0)]
    for w, v in items:
        cand = [(cw + w, cv + v) for cw, cv in pairs if cw + w <= W]
        if not cand:
            continue
        merged = sorted(pairs + cand)
        pruned = []
        best = -1
        for cw, cv in merged:
            if cv > best:
                pruned.append((cw, cv))
                best = cv
        pairs = pruned
    return pairs


def meet_in_middle(items, W):
    n = len(items)
    half = n // 2
    left = _pareto_half(items[:half], W)
    right = _pareto_half(items[half:], W)
    r_weights = [p[0] for p in right]
    r_values = [p[1] for p in right]
    best = 0
    for lw, lv in left:
        rem = W - lw
        i = bisect_right(r_weights, rem) - 1
        if i >= 0:
            tot = lv + r_values[i]
            if tot > best:
                best = tot
    return best


def pareto(items, W):
    return _pareto_half(items, W)[-1][1]


def solve_case(items, W):
    """items: list of (weight, value) as read. Returns max total value."""
    if W <= 0:
        return 0
    usable = [(w, v) for w, v in items if w <= W and v > 0]
    if not usable:
        return 0
    total_w = 0
    total_v = 0
    for w, v in usable:
        total_w += w
        total_v += v
    if total_w <= W:
        return total_v
    n = len(usable)
    cap_cost = n * W  # cell updates for capacity DP
    val_cost = n * total_v  # cell updates for value DP
    # Meet in the middle: ~2^(n/2) subsets per half, each cheap.
    mitm_cost = (1 << (n // 2 + 1)) * 4 if n <= 34 else INF
    if n <= 30 and mitm_cost <= min(cap_cost, val_cost):
        return meet_in_middle(usable, W)
    if cap_cost <= 2_000_000 and cap_cost <= val_cost:
        return dp_capacity(usable, W)
    if val_cost <= 2_000_000:
        return dp_value_capped(usable, total_v, W)
    if n <= 30:
        return meet_in_middle(usable, W)
    if cap_cost <= 2_000_000:
        return dp_capacity(usable, W)
    return pareto(usable, W)


def main():
    in_dir = "/input"
    out_dir = "/output"
    names = os.listdir(in_dir)
    name = names[0]
    with open(os.path.join(in_dir, name), "rb") as f:
        data = f.read()
    nums = list(map(int, data.split()))
    pos = 0
    t = nums[pos]
    pos += 1
    out_lines = []
    for _ in range(t):
        n = nums[pos]
        W = nums[pos + 1]
        pos += 2
        items = []
        for _ in range(n):
            items.append((nums[pos], nums[pos + 1]))
            pos += 2
        out_lines.append(str(solve_case(items, W)))
    os.makedirs(out_dir, exist_ok=True)
    out_name = name[:-3] + ".out" if name.endswith(".in") else name + ".out"
    with open(os.path.join(out_dir, out_name), "w") as f:
        f.write("\n".join(out_lines))
        if out_lines:
            f.write("\n")


if __name__ == "__main__":
    main()
