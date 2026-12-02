full_name = "LORD EMMANUEL LARROBIS"

# Initialize unsorted_array with unique uppercase alphabetic letters only
unsorted_array = []
for char in full_name.upper():
    if char.isalpha() and char not in unsorted_array:
        unsorted_array.append(char)

# Copy unsorted_array into sorted_array
sorted_array = unsorted_array.copy()

# Bubble Sort (Ascending A to Z)
n = len(sorted_array)
for i in range(n):
    swapped = False
    for j in range(0, n - i - 1):
        if sorted_array[j] > sorted_array[j + 1]:
            sorted_array[j], sorted_array[j + 1] = sorted_array[j + 1], sorted_array[j]
            swapped = True
    if not swapped:
        break

# Display results
print("Full Name:", full_name)
print("Unsorted Array (Unique Letters):", unsorted_array)
print("Sorted Array (Ascending A-Z):", sorted_array)