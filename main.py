import os
from bisect import bisect_right

INF = 1 << 62


def solve_cap(items, W):
    dp = [0] * (W + 1)
    for w, v in items:
        cand = [x + v for x in dp[:W + 1 - w]]
        dp[w:] = list(map(max, dp[w:], cand))
    return dp[W]


def solve_val(items, W):
    tv = 0
    for _, v in items:
        tv += v
    dp = [INF] * (tv + 1)
    dp[0] = 0
    for w, v in items:
        cand = [x + w for x in dp[:tv + 1 - v]]
        dp[v:] = list(map(min, dp[v:], cand))
    ans = 0
    for v in range(tv, -1, -1):
        if dp[v] <= W:
            ans = v
            break
    return ans


def _subsets(items):
    res = [(0, 0)]
    for w, v in items:
        res = res + [(a + w, b + v) for a, b in res]
    return res


def solve_mitm(items, W):
    n = len(items)
    half = n // 2
    left = _subsets(items[:half])
    right = _subsets(items[half:])
    right.sort()
    rw = []
    rv = []
    best = -1
    for w, v in right:
        if v > best:
            rw.append(w)
            rv.append(v)
            best = v
    ans = 0
    for w, v in left:
        if w > W:
            continue
        i = bisect_right(rw, W - w) - 1
        if i >= 0:
            tot = v + rv[i]
            if tot > ans:
                ans = tot
    return ans


def solve_frontier(items, W):
    frontier = [(0, 0)]
    for w, v in items:
        new = [(a + w, b + v) for a, b in frontier if a + w <= W]
        a_list = frontier
        b_list = new
        out = []
        p = q = 0
        la, lb = len(a_list), len(b_list)
        while p < la or q < lb:
            if q >= lb or (p < la and a_list[p][0] <= b_list[q][0]):
                cand = a_list[p]
                p += 1
            else:
                cand = b_list[q]
                q += 1
            if out and out[-1][1] >= cand[1]:
                continue
            out.append(cand)
        frontier = out
    return frontier[-1][1] if frontier else 0


def dedup_weight(items):
    best = {}
    for w, v in items:
        if v > best.get(w, -1):
            best[w] = v
    return list(best.items())


def dedup_value(items):
    best = {}
    for w, v in items:
        if w < best.get(v, INF):
            best[v] = w
    return [(w, v) for v, w in best.items()]


def solve_case(items, W):
    usable = [(w, v) for w, v in items if w <= W and v > 0]
    n = len(usable)
    if n == 0 or W == 0:
        return 0
    if n == 1:
        return usable[0][1]
    tw = 0
    tv = 0
    for w, v in usable:
        tw += w
        tv += v
    if tw <= W:
        return tv
    cost_cap = n * W
    cost_val = n * tv
    if cost_cap <= 2000000 and cost_cap <= cost_val:
        if n > W:
            usable = dedup_weight(usable)
        return solve_cap(usable, W)
    if cost_val <= 2000000:
        if n > 1000:
            usable = dedup_value(usable)
        return solve_val(usable, W)
    if n <= 30:
        return solve_mitm(usable, W)
    if cost_cap <= 2000000:
        return solve_cap(usable, W)
    return solve_frontier(usable, W)


def main():
    in_dir = "/input"
    out_dir = "/output"
    names = os.listdir(in_dir)
    name = names[0]
    with open(os.path.join(in_dir, name), "rb") as f:
        data = f.read()
    nums = list(map(int, data.split()))
    idx = 0
    T = nums[idx] if nums else 0
    idx += 1
    out = []
    for _ in range(T):
        N = nums[idx]
        W = nums[idx + 1]
        idx += 2
        items = []
        for _ in range(N):
            items.append((nums[idx], nums[idx + 1]))
            idx += 2
        out.append(str(solve_case(items, W)))
    os.makedirs(out_dir, exist_ok=True)
    stem = name[:-3] if name.endswith(".in") else name
    with open(os.path.join(out_dir, stem + ".out"), "w") as f:
        f.write("\n".join(out) + "\n")


if __name__ == "__main__":
    main()
