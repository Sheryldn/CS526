====================================================================
Problem 1: Merge Sort, Quick Sort, and Insertion Sort
====================================================================

Commands to run:
python merge_sort.py inputs/small.txt
python merge_sort.py inputs/medium.txt
python merge_sort.py inputs/large.txt

python quick_sort.py inputs/small.txt
python quick_sort.py inputs/medium.txt
python quick_sort.py inputs/large.txt

python insertion_sort.py inputs/small.txt
python insertion_sort.py inputs/medium.txt
python insertion_sort.py inputs/large.txt

Pivot Choice for Quick Sort:
I chose the "Median-of-Three" rule. This avoids the O(n^2) worst-case time complexity when the input array is already sorted or reverse-sorted.

Algorithm:
1. Merge Sort: Uses a divide-and-conquer strategy. It recursively splits the array into two halves until subarrays of size 1 are reached. During the merge step, it uses two pointers to compare the smallest unpicked elements from the left and right sorted subarrays, appending the smaller element into a new result array until all elements are merged in sorted order.
2. Quick Sort: Picks a pivot element using the median-of-three rule and moves it to the end. During partitioning, it maintains a boundary index `i` for elements less than or equal to the pivot. As `j` scans the subarray, any element `<= pivot` is swapped to the left side of the boundary. Finally, the pivot is placed at `i + 1`, ensuring all elements to its left are `<= pivot` and all elements to its right are `> pivot`, followed by recursive calls on both partitions.
3. Insertion Sort: Divides the array conceptually into a sorted prefix and an unsorted suffix. For each element `key` in the unsorted part, it shifts elements in the sorted prefix that are greater than `key` one position to the right, creating the correct gap to insert `key` while keeping the prefix sorted.

====================================================================
Problem 2: LSD Radix Sort
====================================================================

Commands to run:
python radix_sort.py inputs/radix_small.txt
python radix_sort.py inputs/radix_medium.txt
python radix_sort.py inputs/radix_large.txt

Radix Choice:Base 10.

How Radix Sort Works & Why Stability is Required:

LSD Radix Sort processes integers digit by digit, starting from the units place (10^0) up to the most significant digit of the maximum number. In each pass, it uses a custom Counting Sort to group numbers based on their current digit.
Each digit pass MUST be stable so that the relative ordering established by previous digit passes is preserved when two numbers share the same digit in the current pass. For example, when sorting 21 and 25, the first pass puts 21 before 25 (since 1 < 5). In the second pass, both have the tens digit '2'; stability ensures 21 stays ahead of 25 rather than reversing their order.

====================================================================
Problem 3: Gale-Shapley Algorithm
====================================================================

Commands to run:
python gale_shapley.py inputs/marraige_ten.txt
python gale_shapley.py inputs/marriage_hundred.txt
python gale_shapley.py inputs/marraige_thousand.txt
python gale_shapley.py inputs/badInput.txt

Data Structures Used:

- Men's Preferences (`men_prefs`): A dictionary mapping each man's name (string) to a list of women's names ordered from most preferred to least preferred. An auxiliary dictionary `next_proposal_idx` tracks the index of the next woman each man will propose to.
- Women's Rankings (`women_rank`): A dictionary mapping each woman's name to an inner dictionary `{man_name: rank_integer}` (where 0 is highest preference). This allows a woman to compare her current partner and a new proposer in O(1) constant time.
- Current Matches (`woman_partner`): A dictionary mapping each currently matched woman's name to her matched man's name.
- Unmatched Men (`free_men`): A `collections.deque` initialized with all men, enabling O(1) pop and append operations as men become unmatched or get rejected.

Why the Final Matching is Stable:

Suppose for contradiction that the final matching is unstable, meaning there exists a man M and a woman W who are not paired together, yet M prefers W over his final partner W', and W prefers M over her final partner M'.
Since men propose in decreasing order of preference and M prefers W to W', M must have proposed to W at some point before proposing to W'.
When M proposed to W, either W rejected M immediately, or W initially accepted M and later broke off the engagement for another man she preferred even more. Because a woman's sequence of partners only strictly improves over the course of the algorithm, W's final partner M' must be someone she prefers over M. This contradicts the assumption that W prefers M to M'. Therefore, no unstable pair can exist.