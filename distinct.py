def solution(A):
    # If the list is empty, there are 0 distinct numbers
    if len(A) == 0:
        return 0

    # Sort the list so identical numbers are next to each other
    A.sort()

    # Start the counter at 1 for the very first element
    distinct_count = 1

    # Compare each element with the one right before it
    for i in range(1, len(A)):
        if A[i] != A[i - 1]:
            distinct_count += 1

    return distinct_count
