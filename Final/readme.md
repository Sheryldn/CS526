Problem 1: The Longest Ski Run 

How to Run:

python3 P1.py < ski_input1.txt

Algorithm Explanation:

1. Turning the Mountain into a Graph:

   The m x n altitude grid is modeled as a Directed Acyclic Graph.Each cell (r, c) represents a vertex. A directed edge exists from cell A to an adjacent cell B (any of its 8 horizontal, vertical, or diagonal neighbors) if and only if Altitude(A) > Altitude(B). Because every valid move goes to a strictly lower altitude, the graph is guaranteed to have no cycles.

2. Processing Order and Dynamic Programming:

   All cells are flattened into a single list of (altitude, row, col) tuples and sorted in ascending order of altitude. Processing the cells from lowest altitude to highest altitude follows a reverse topological order of the DAG.



   We maintain a 2D DP table where dp[r][c] stores the maximum number of steps (path length) starting from cell (r, c). When processing cell (r, c),every adjacent neighbor with a strictly lower altitude has already been processed, so its optimal path length is known:
   
   dp[r][c] = 1 + max(dp[nr][nc]) over all lower neighbors (nr, nc).

   If no neighbor has a strictly lower altitude, dp[r][c] remains 0.

  This iterative bottom-up approach avoids Python's recursion depth limits on large grids (up to 1000 x 1000) and runs in O(m*n log(m*n)) time.


Problem 2: Save the Village from Flooding


How to Run:

python3 P2.py < flood_1.txt



Algorithm Explanation:

1. Greedy Choice and Why It Minimizes Flooding:

   In each time unit t, the algorithm always chooses to fix the currently unfixed crack with the largest size.

   Why this is optimal: At the end of every time unit, all remaining unfixed cracks grow by exactly 1 unit. Therefore, the size difference between any two unfixed cracks remains constant over time. Suppose crack A is larger than crack B (A > B). Fixing B instead of A leaves crack A open, which adds (A - B) more units of water to the village in every subsequent time unit until A is finally fixed. Because floodwater can never drop below 0,having more inflow at any step can only increase (never decrease) the water level at all future steps. Thus, greedily fixing the largest crack minimizes the floodwater level at every single time unit.



2. Time Optimizations for Large Inputs:

   To handle files with nearly 1,000,000 cracks efficiently (O(N log N) time):

   - Lazy Size Offset with a Max-Heap: Updating the size of every unfixed crack by +1 at the end of each time unit would take O(N^2) time. Instead, since a crack appearing at time t_appear with initial size s has an actual size of (s - t_appear) + t at any time t, we store the constant relative value (s - t_appear) in a max-heap (negated for Python's min-heap heapq). We also maintain a running sum `sum_rel` of all relative sizes currently in the heap. At time t, the exact total water inflow from all unfixed cracks is computed in O(1) time as:

         sum_rel + len(max_heap) * t.

   - Idle Time Skipping: Whenever all currently appeared cracks have been fixed and the next crack does not appear until a future time `next_t`, the algorithm jumps directly from `t` to `next_t` in O(1) time, subtracting `(next_t - t) * drain` from the floodwater (clamped at 0) instead of simulating empty time steps one by one.

Problem 3: Paving the Park Trails Using Kruskal's Algorithm

How to Run:
python3 P3.py < park_input1.txt

Algorithm Explanation:

1. Union-Find Structure and Cycle Detection:

   The custom UnionFind class tracks connected components using two dictionaries: `parent` (mapping each site to its parent in the tree) and `rank` (an upper bound on tree height to keep trees balanced), along with `num_components` to track how many disjoint sets remain.

   - `find(x)` locates the root representative of site x and applies path compression, pointing visited nodes directly to the root for near-O(1) amortized lookups.

   - `union(x, y)` calls `find(x)` and `find(y)`. If both sites share the same root (`root_x == root_y`), they are already connected by a path of paved trails; adding this trail would form a cycle, so `union` returns False and the trail is rejected. Otherwise, the tree with the smaller rank is attached under the root of the larger-rank tree, and `num_components` is decremented by 1.

2. Heart of the Algorithm:

   Kruskal's algorithm builds a Minimum Spanning Tree by greedily selecting the lowest-cost trails that do not form cycles:

   - All trails are stored with their cost, original input index, endpoints,and raw input line, then sorted by `(cost, index)`. This guarantees ascending cost order while breaking ties strictly by input order.

   - The algorithm iterates through the sorted trails and calls `union(u, v)` on each trail's endpoints. Self-loops and redundant parallel trails are naturally ignored because their endpoints already share the same root.

   - As soon as `num_components == 1`, all sites are connected and the loop terminates immediately.

   - Edge cases such as a single-site park (0 trails, cost 0) and disconnected parks (`num_components > 1`, printing "Cannot connect all sites") are handled explicitly.