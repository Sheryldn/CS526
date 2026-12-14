import sys
import heapq

def solve():
    if len(sys.argv) > 1:
        f = open(sys.argv[1], 'r')
    else:
        f = sys.stdin

    lines = f.read().split()
    if len(sys.argv) > 1:
        f.close()

    if not lines:
        return

    n = int(lines[0])
    threshold = int(lines[1])
    drain = int(lines[2])

    cracks = []
    idx = 3
    for _ in range(n):
        t = int(lines[idx])
        s = int(lines[idx + 1])
        cracks.append((t, s))
        idx += 2

    max_heap = []
    sum_rel = 0
    water = 0
    max_water = 0
    t = 0
    i = 0

    while i < n or max_heap:
        while i < n and cracks[i][0] == t:
            rel_size = cracks[i][1] - t
            heapq.heappush(max_heap, -rel_size)
            sum_rel += rel_size
            i += 1

        if not max_heap:
            next_t = cracks[i][0]
            dt = next_t - t
            water = max(0, water - dt * drain)
            t = next_t
            continue

        largest_rel = -heapq.heappop(max_heap)
        sum_rel -= largest_rel

        current_total_crack_size = sum_rel + len(max_heap) * t
        water = max(0, water + current_total_crack_size - drain)

        if water >= threshold:
            print("FLOOD")
            print(t)
            print(water)
            return

        if water > max_water:
            max_water = water

        t += 1

    print("SAFE")
    print(max_water)

if __name__ == '__main__':
    solve()