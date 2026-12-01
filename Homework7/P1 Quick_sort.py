import sys

def read_integers(filename):
    nums = []
    with open(filename, 'r') as f:
        for line in f:
            stripped = line.strip()
            if stripped:
                nums.append(int(stripped))
    return nums

def median_of_three(arr, low, high):
    mid = (low + high) // 2
    if arr[low] > arr[mid]:
        arr[low], arr[mid] = arr[mid], arr[low]
    if arr[low] > arr[high]:
        arr[low], arr[high] = arr[high], arr[low]
    if arr[mid] > arr[high]:
        arr[mid], arr[high] = arr[high], arr[mid]
    # 将中位数放到 high 位置作为 pivot
    arr[mid], arr[high] = arr[high], arr[mid]
    return arr[high]

def partition(arr, low, high):
    pivot = median_of_three(arr, low, high)
    i = low - 1
    for j in range(low, high):
        if arr[j] <= pivot:
            i += 1
            arr[i], arr[j] = arr[j], arr[i]
    arr[i + 1], arr[high] = arr[high], arr[i + 1]
    return i + 1

def quick_sort(arr, low, high):
    if low < high:
        pi = partition(arr, low, high)
        quick_sort(arr, low, pi - 1)
        quick_sort(arr, pi + 1, high)

def main():
    if len(sys.argv) < 2:
        print("Usage: python3 quick_sort.py <input_file>")
        sys.exit(1)
        
    nums = read_integers(sys.argv[1])
    print("Input values:")
    for x in nums:
        print(x)
        
    if len(nums) > 1:
        quick_sort(nums, 0, len(nums) - 1)
        
    print("\nSorted values:")
    for x in nums:
        print(x)

if __name__ == "__main__":
    main()