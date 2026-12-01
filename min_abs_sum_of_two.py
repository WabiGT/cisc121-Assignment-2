def solution(A):
    # Sort the array in ascending order (Time: O(N log N))
    A.sort()
    left = 0
    right = len(A) - 1
    min_abs_sum = float('inf')

    # Use <= because an element is allowed to be paired with itself (P == Q)
    while left <= right:
        current_sum = A[left] + A[right]
        
        # Update the minimum absolute sum found so far
        min_abs_sum = min(min_abs_sum, abs(current_sum))

        if current_sum < 0:
            # Sum is too negative; move left pointer right to increase the sum
            left += 1
        elif current_sum > 0:
            # Sum is too positive; move right pointer left to decrease the sum
            right -= 1
        else:
            # 0 is the lowest possible absolute sum
            return 0

    return min_abs_sum
