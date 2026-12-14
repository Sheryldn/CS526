import sys

class UnionFind:
    def __init__(self, sites):
        self.parent = {site: site for site in sites}
        self.rank = {site: 0 for site in sites}
        self.num_components = len(sites)

    def find(self, x):
        if self.parent[x] != x:
            self.parent[x] = self.find(self.parent[x])
        return self.parent[x]

    def union(self, x, y):
        root_x = self.find(x)
        root_y = self.find(y)
        if root_x == root_y:
            return False
        if self.rank[root_x] < self.rank[root_y]:
            self.parent[root_x] = root_y
        elif self.rank[root_x] > self.rank[root_y]:
            self.parent[root_y] = root_x
        else:
            self.parent[root_y] = root_x
            self.rank[root_x] += 1
        self.num_components -= 1
        return True

def solve():
    if len(sys.argv) > 1:
        with open(sys.argv[1], 'r') as f:
            lines = [line.strip() for line in f if line.strip()]
    else:
        lines = [line.strip() for line in sys.stdin if line.strip()]

    if not lines:
        return

    sites = lines[0].split()
    num_sites = len(sites)

    if num_sites <= 1:
        print("Trails to pave:")
        print("Total cost: 0")
        return

    edges = []
    for idx, line in enumerate(lines[1:]):
        parts = line.split()
        u, v, cost = parts[0], parts[1], int(parts[2])
        edges.append((cost, idx, u, v, line))

    edges.sort(key=lambda x: (x[0], x[1]))

    uf = UnionFind(sites)
    mst_edges = []
    total_cost = 0

    for cost, _, u, v, raw_line in edges:
        if uf.union(u, v):
            mst_edges.append(raw_line)
            total_cost += cost
            if uf.num_components == 1:
                break

    if uf.num_components > 1:
        print("Cannot connect all sites")
    else:
        print("Trails to pave:")
        for edge_str in mst_edges:
            print(f"  {edge_str}")
        print(f"Total cost: {total_cost}")

if __name__ == '__main__':
    solve()