"""
===========================================================
UNIT 7 DISCUSSION: SORTING ALGORITHMS (BUBBLE SORT VS MERGE SORT)
===========================================================

STUDENT INSTRUCTIONS:

This project explores two fundamental sorting algorithms:
- Bubble Sort (iterative, comparison-based)
- Merge Sort (recursive, divide-and-conquer)

Your goal is to demonstrate both your coding ability and your
understanding of algorithm efficiency and behavior.
"""

import time
import random

def bubble_sort(lst):
    """
    TODO (Student):
    Implement Bubble Sort.

    Requirements:
    - Create a copy of the original list.
    - Compare adjacent elements.
    - Swap elements when they are out of order.
    - Continue until the list is sorted.
    - Return the sorted list.
    - Add meaningful comments.

    """
    # original list
    arr = lst.copy()
    n = len(arr)

    for i in range(n - 1):
        swapped = False

        for j in range(n - i - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                swapped = True

        if not swapped:
            break

    return arr


def merge_sort(lst):
    """
    TODO (Student):
    Implement Merge Sort.

    Requirements:
    - Use recursion.
    - Divide the list into smaller halves.
    - Sort each half recursively.
    - Merge the sorted halves together.
    - Return the sorted list.
    - Add meaningful comments.

    """
    if len(lst) <= 1:
        return lst.copy()

    mid = len(lst) // 2

    left = merge_sort(lst[:mid])
    right = merge_sort(lst[mid:])

    return merge(left, right)


def merge(left, right):
    """
    TODO (Student):
    Implement the merge step used by Merge Sort.

    Requirements:
    - Compare values from the left and right lists.
    - Build a new sorted result list.
    - Append any remaining values.
    - Return the merged sorted list.
    - Add meaningful comments.
    """
    result = []
    i = 0
    j = 0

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
    print("=== UNIT 7: SORTING ALGORITHMS ===")

    # ===============================
    # TODO (Student): DATASET #1
    # ===============================
    #
    # Requirements:
    # 1. Create an unsorted list containing at least 7 values.
    # 2. Display the original list.
    # 3. Sort the list using Bubble Sort.
    # 4. Sort the same list using Merge Sort.
    # 5. Clearly label and display all results.

    print("\n=== DATASET #1 ===")
    dataset1 = [64, 34, 25, 12, 22, 11, 90]

    print("Original list:", dataset1)
    print("Bubble Sort:", bubble_sort(dataset1))
    print("Merge Sort:", merge_sort(dataset1))

    # ===============================
    # TODO (Student): DATASET #2
    # ===============================
    #
    # Requirements:
    # 1. Create a second dataset.
    # 2. Use different values than Dataset #1.
    # 3. Sort using both algorithms.
    # 4. Compare the results.

    print("\n=== DATASET #2 ===")
    dataset2 = [45, 18, 72, 3, 56, 29, 81, 10]

    bubble_result = bubble_sort(dataset2)
    merge_result = merge_sort(dataset2)

    print("Original list:", dataset2)
    print("Bubble Sort:", bubble_result)
    print("Merge Sort:", merge_result)
    print("Results match:", bubble_result == merge_result)
    # ===============================
    # TODO (Student): EDGE CASES
    # ===============================
    #
    # Demonstrate at least two edge cases.
    #
    # Example ideas:
    # - Empty list
    # - Already sorted list
    # - Reverse-sorted list
    # - List with duplicate values
    # - Single-element list
    #
    # Explain what happens in each case.

    print("\n=== EDGE CASE TESTS ===")
    empty_list = []

    print("\nEmpty list:", empty_list)
    print("Bubble Sort:", bubble_sort(empty_list))
    print("Merge Sort:", merge_sort(empty_list))

    sorted_list = [1, 2, 3, 4, 5]

    print("\nSorted list:", sorted_list)
    print("Bubble Sort:", bubble_sort(sorted_list))
    print("Merge Sort:", merge_sort(sorted_list))

    duplicate_list = [5, 2, 5, 3, 2, 1]

    print("\nList with duplicates:", duplicate_list)
    print("Bubble Sort:", bubble_sort(duplicate_list))
    print("Merge Sort:", merge_sort(duplicate_list))

    print("\n=== PERFORMANCE ANALYSIS ===")

    for size in [100, 1000, 5000]:
        dataset = [random.randint(1, 10000) for i in range(size)]

        start = time.perf_counter()
        bubble_sort(dataset)
        bubble_time = time.perf_counter() - start

        start = time.perf_counter()
        merge_sort(dataset)
        merge_time = time.perf_counter() - start

        print("\nDataset size:", size)
        print("Bubble Sort time:", bubble_time)
        print("Merge Sort time:", merge_time)

    print("\nBubble Sort: O(n^2) average and worst case")
    print("Bubble Sort: O(n) best case")
    print("Merge Sort: O(n log n)")

    print("\n=== REAL-WORLD SORTING EXAMPLE ===")

    prices = [49.99, 19.99, 89.99, 9.99, 34.99]

    print("Original prices:", prices)
    print("Bubble Sort:", bubble_sort(prices))
    print("Merge Sort:", merge_sort(prices))

if __name__ == "__main__":
    main()