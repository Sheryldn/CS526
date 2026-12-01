import sys

def read_integers(filename):
    nums = []
    with open(filename, 'r') as f:
        for line in f:
            stripped = line.strip()
            if stripped:
                val = int(stripped)
                if val < 0:
                    raise ValueError("Radix sort only accepts non-negative integers.")
                nums.append(val)
    return nums

def counting_sort_by_digit(arr, exp, base=10):
    n = len(arr)
    output = [0] * n
    count = [0] * base

    
    for i in range(n):
        digit = (arr[i] // exp) % base
        count[digit] += 1

    
    for i in range(1, base):
        count[i] += count[i - 1]

    
    for i in range(n - 1, -1, -1):
        digit = (arr[i] // exp) % base
        output[count[digit] - 1] = arr[i]
        count[digit] -= 1

    
    for i in range(n):
        arr[i] = output[i]

def radix_sort(arr):
    if not arr:
        return
    
    max_val = arr[0]
    for x in arr:
        if x > max_val:
            max_val = x

    exp = 1
    while max_val // exp > 0:
        counting_sort_by_digit(arr, exp, base=10)
        exp *= 10

def main():
    if len(sys.argv) < 2:
        print("Usage: python3 radix_sort.py <input_file>")
        sys.exit(1)
        
    nums = read_integers(sys.argv[1])
    print("Input values:")
    for x in nums:
        print(x)
        
    radix_sort(nums)
    print("\nSorted values:")
    for x in nums:
        print(x)

if __name__ == "__main__":
    main()