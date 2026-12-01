def solution(A):
    # Fewer than 3 elements cannot form a triangle
    if len(A) < 3:
        return 0

    # Sort the array in ascending order (Time: O(N log N))
    A.sort()

    # Check every triplet of adjacent elements
    for i in range(len(A) - 2):
        # Because A[i] <= A[i+1] <= A[i+2], we only need to verify
        # that the sum of the two smaller sides exceeds the largest side
        if A[i] + A[i + 1] > A[i + 2]:
            return 1

    # No valid triangular triplet was found
    return 0
