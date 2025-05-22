def solve_running_in_rain(n, arr):
    """
    Minimize maximum water level while running through obstacles.
    Uses binary search with validation.
    """
    def can_cross(water_level):
        # Check if we can cross with this water level
        i = 0
        while i < n:
            if arr[i] > water_level:
                return False
            if i + 1 < n and arr[i + 1] <= water_level:
                i += 1
            elif i + 2 < n and arr[i + 2] <= water_level:
                i += 2
            else:
                return False
        return True
    
    # Binary search for minimum water level
    left, right = 0, max(arr) + 1
    answer = right
    
    while left <= right:
        mid = (left + right) // 2
        if can_cross(mid):
            answer = mid
            right = mid - 1
        else:
            left = mid + 1
    
    return answer

if __name__ == "__main__":
    import sys
    input = sys.stdin.read
    data = input().split()
    
    t = int(data[0])
    idx = 1
    
    for _ in range(t):
        n = int(data[idx])
        idx += 1
        arr = list(map(int, data[idx:idx + n]))
        idx += n
        result = solve_running_in_rain(n, arr)
        print(result)

