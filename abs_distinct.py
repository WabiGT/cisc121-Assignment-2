def solution(A):
    # Initialize two pointers at the opposite ends of the sorted array
    left = 0
    right = len(A) - 1
    count = 0
    last_seen = None

    # Move inward from both ends until the pointers meet (Time: O(N), Space: O(1))
    while left <= right:
        abs_left = abs(A[left])
        abs_right = abs(A[right])

        # Pick the larger absolute value and advance that pointer inward
        if abs_left >= abs_right:
            current = abs_left
            left += 1
        else:
            current = abs_right
            right -= 1

        # Count only if this absolute value hasn't been recorded yet
        if current != last_seen:
            count += 1
            last_seen = current

    return count
