import sys

def read_integers(filename):
    nums = []
    with open(filename, 'r') as f:
        for line in f:
            stripped = line.strip()
            if stripped:
                nums.append(int(stripped))
    return nums

def insertion_sort(arr):
    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1
        while j >= 0 and arr[j] > key:
            arr[j + 1] = arr[j]
            j -= 1
        arr[j + 1] = key

def main():
    if len(sys.argv) < 2:
        print("Usage: python3 insertion_sort.py <input_file>")
        sys.exit(1)
        
    nums = read_integers(sys.argv[1])
    print("Input values:")
    for x in nums:
        print(x)
        
    insertion_sort(nums)
    print("\nSorted values:")
    for x in nums:
        print(x)

if __name__ == "__main__":
    main()