import sys

def solve():
    if len(sys.argv) > 1:
        with open(sys.argv[1], 'r') as f:
            data = f.read().split()
    else:
        data = sys.stdin.read().split()

    if not data:
        return

    m = int(data[0])
    n = int(data[1])
    grid = []
    cells = []
    idx = 2

    for r in range(m):
        row = []
        for c in range(n):
            val = int(data[idx])
            idx += 1
            row.append(val)
            cells.append((val, r, c))
        grid.append(row)

    cells.sort()

    dp = [[0] * n for _ in range(m)]
    directions = [
        (-1, -1), (-1, 0), (-1, 1),
        (0, -1),           (0, 1),
        (1, -1),  (1, 0),  (1, 1)
    ]

    max_len = 0
    for val, r, c in cells:
        best_next = -1
        for dr, dc in directions:
            nr, nc = r + dr, c + dc
            if 0 <= nr < m and 0 <= nc < n and grid[nr][nc] < val:
                if dp[nr][nc] > best_next:
                    best_next = dp[nr][nc]
        if best_next != -1:
            dp[r][c] = best_next + 1
            if dp[r][c] > max_len:
                max_len = dp[r][c]

    print(max_len)

if __name__ == '__main__':
    solve()