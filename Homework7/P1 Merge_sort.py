import sys

def read_integers(filename):
    nums = []
    with open(filename, 'r') as f:
        for line in f:
            stripped = line.strip()
            if stripped:
                nums.append(int(stripped))
    return nums

def merge_sort(arr):
    if len(arr) <= 1:
        return arr
    mid = len(arr) // 2
    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])
    return merge(left, right)

def merge(left, right):
    result = []
    i = j = 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1
    result.extend(left[i:])
    result.extend(right[j:])
    return result

def main():
    if len(sys.argv) < 2:
        print("Usage: python3 merge_sort.py <input_file>")
        sys.exit(1)
    
    nums = read_integers(sys.argv[1])
    print("Input values:")
    for x in nums:
        print(x)
        
    sorted_nums = merge_sort(nums)
    print("\nSorted values:")
    for x in sorted_nums:
        print(x)

if __name__ == "__main__":
    main()