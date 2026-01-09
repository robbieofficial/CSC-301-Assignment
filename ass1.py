arr = [5, 8, 16, 10, 3, 1, 4]

n = len(arr)
for i in range(n):
    for j in range(0, n - i - 1):
        if arr[j] > arr[j + 1]:
            arr[j], arr[j + 1] = arr[j + 1], arr[j]

print("Bubble Sort:", arr)


# Time Complexity

# Worst case: O(n²)

# Average case: O(n²)

# Best case: O(n)