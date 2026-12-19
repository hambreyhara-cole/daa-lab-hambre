"""
BSCS 2206L - Design and Analysis of Algorithms
Laboratory Activity No. 1: Lab Setup and Your First Algorithms

Name: Yhara Cole Q. Hambre
Section: 2206L
Date: 12/19/2026

Study this reference carefully and make sure you can explain every line before
submitting your own work, as required by the lab's AI policy.
"""

import sys
import time


# ---------------------------------------------------------------------------
# Part 1 - Test the Python environment
# ---------------------------------------------------------------------------
def part_1_environment_test():
    print("PART 1: PYTHON ENVIRONMENT")
    print("Python version:", sys.version.split()[0])
    print("Hello, algorithms!")
    print()


# ---------------------------------------------------------------------------
# Part 4 - FindMax
# ---------------------------------------------------------------------------
def find_max_v1(numbers):
    """Original buggy version supplied in the activity sheet."""
    max_val = 0
    for number in numbers:
        if number > max_val:
            max_val = number
    return max_val


def find_max(numbers):
    """Return the largest item in a non-empty list."""
    if len(numbers) == 0:
        raise ValueError("find_max() needs at least one item")

    max_val = numbers[0]
    for index in range(1, len(numbers)):
        if numbers[index] > max_val:
            max_val = numbers[index]
    return max_val


def part_4_find_max_tests():
    print("PART 4: FINDMAX")

    test_cases = [
        ("Normal", [4, 9, 2, 7], 9),
        ("Negatives", [-5, -2, -9], -2),
        ("One item", [5], 5),
        ("All the same", [3, 3, 3], 3),
        ("Sorted backwards", [4, 3, 2, 1], 4),
    ]

    print("Testing the original find_max_v1:")
    for label, numbers, answer in test_cases:
        result = find_max_v1(numbers)
        print(f"{label:17} input={numbers}, returned={result}, correct={answer}")

    print("\nTesting the corrected find_max with assertions:")
    assert find_max([4, 9, 2, 7]) == 9
    assert find_max([-5, -2, -9]) == -2
    assert find_max([5]) == 5
    assert find_max([3, 3, 3]) == 3
    assert find_max([4, 3, 2, 1]) == 4

    try:
        find_max([])
    except ValueError as error:
        print("Empty-list test raised a clear error:", error)
    else:
        raise AssertionError("find_max([]) should raise ValueError")

    print("All 6 Part 4 tests passed!\n")


# ---------------------------------------------------------------------------
# Part 5 - Linear search versus binary search
# ---------------------------------------------------------------------------
def linear_search(numbers, key):
    """Return (index, checks) using linear search."""
    checks = 0
    for index in range(len(numbers)):
        checks += 1
        if numbers[index] == key:
            return index, checks
    return -1, checks


def binary_search(numbers, key):
    """Return (index, checks) using binary search on a sorted list."""
    low, high = 0, len(numbers) - 1
    checks = 0

    while low <= high:
        mid = (low + high) // 2
        checks += 1

        if numbers[mid] == key:
            return mid, checks
        if key < numbers[mid]:
            high = mid - 1
        else:
            low = mid + 1

    return -1, checks


def part_5_search_tests():
    print("PART 5: LINEAR SEARCH VS. BINARY SEARCH")
    numbers = [2, 5, 8, 12, 16, 23, 38, 56, 72, 91]

    print("Initial search tests:")
    for key in [23, 2, 91, 40]:
        linear_index, linear_checks = linear_search(numbers, key)
        binary_index, binary_checks = binary_search(numbers, key)
        assert linear_index == binary_index
        print(
            f"key={key:2}: index={linear_index:2}, "
            f"linear checks={linear_checks}, binary checks={binary_checks}"
        )

    print("\nWorst-case search counts (key = n, so it is not in the list):")
    print(f"{'n':>10} {'Linear':>10} {'Binary':>10} {'Linear/Binary':>15}")
    for size in [10, 100, 1_000, 10_000, 100_000, 1_000_000]:
        sorted_numbers = list(range(size))
        _, linear_checks = linear_search(sorted_numbers, size)
        _, binary_checks = binary_search(sorted_numbers, size)
        ratio = linear_checks / binary_checks
        print(f"{size:>10,} {linear_checks:>10,} {binary_checks:>10,} {ratio:>15.2f}")
    print()


# ---------------------------------------------------------------------------
# Part 6 - Steps versus seconds
# ---------------------------------------------------------------------------
def part_6_timing():
    print("PART 6: TIMING")
    size = 1_000_000
    numbers = list(range(size))

    print(f"Timing searches for a missing item in a sorted list of {size:,} items.")
    print("Run        Linear (s)       Binary (s)       Linear/Binary")

    for run_number in range(1, 4):
        start = time.perf_counter()
        linear_search(numbers, size)
        linear_time = time.perf_counter() - start

        start = time.perf_counter()
        binary_search(numbers, size)
        binary_time = time.perf_counter() - start

        print(
            f"{run_number:<10} {linear_time:<16.6f} {binary_time:<16.6f} "
            f"{linear_time / binary_time:,.0f}x"
        )
    print()


# ---------------------------------------------------------------------------
# Part 7 - AI code review
# ---------------------------------------------------------------------------
# Example AI-generated code to review. This is deliberately kept separate from
# the Part 4 solution so its behavior can be evaluated independently.
def ai_generated_largest(numbers):
    return max(numbers)


def part_7_ai_review():
    print("PART 7: AI CODE REVIEW")
    print("AI-generated function: return max(numbers)")
    print("Normal input [4, 9, 2, 7]:", ai_generated_largest([4, 9, 2, 7]))
    print("Negative input [-5, -2, -9]:", ai_generated_largest([-5, -2, -9]))

    try:
        ai_generated_largest([])
    except ValueError as error:
        print("Empty input behavior:", error)

    print("Review note: max(numbers) checks all items conceptually, so it is O(n).")
    print("Review note: max([]) raises ValueError because there is no largest item.")
    print()


def main():
    part_1_environment_test()
    part_4_find_max_tests()
    part_5_search_tests()
    part_6_timing()
    part_7_ai_review()


if __name__ == "__main__":
    main()