arr = [5, 8, 16, 10, 3, 1, 4]

n = len(arr)
for i in range(n):
    min_index = i
    for j in range(i + 1, n):
        if arr[j] < arr[min_index]:
            min_index = j
    arr[i], arr[min_index] = arr[min_index], arr[i]

print("Selection Sort:", arr)


# Time Complexity

# Best case: O(n²)

# Average case: O(n²)

# Worst case: O(n²)