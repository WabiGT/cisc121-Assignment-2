def solution(A):
    # Sort the array in ascending order (Time: O(N log N))
    A.sort()
    n = len(A)

    # Case 1: Product of the three largest numbers at the end of the sorted list
    top_three = A[n - 1] * A[n - 2] * A[n - 3]

    # Case 2: Product of the two smallest (most negative) numbers and the largest number
    two_negatives_and_max = A[0] * A[1] * A[n - 1]

    # Return whichever option produces the larger value
    return max(top_three, two_negatives_and_max)
