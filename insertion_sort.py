# Insertion Sort Algorithm - MSCS532 Assignment 1
def insertion_sort_desc(arr):
    # Traverse through the array
    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1

        # Move elements smaller than key to one position ahead
        while j >= 0 and arr[j] < key:
            arr[j + 1] = arr[j]
            j -= 1

        arr[j + 1] = key

    return arr


# Example array
numbers = [12, 5, 9, 3, 15, 7]

# Call the function
sorted_numbers = insertion_sort_desc(numbers)

print("Sorted in decreasing order:")

print(sorted_numbers)
