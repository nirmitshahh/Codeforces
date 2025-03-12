def min_radius(n, m, cities, towers):
    """
    Find minimum radius needed to cover all cities with cellular towers.
    Uses binary search to find optimal radius.
    """
    def can_cover(radius):
        tower_idx = 0
        for city in cities:
            while tower_idx < m and towers[tower_idx] < city - radius:
                tower_idx += 1
            if tower_idx >= m or towers[tower_idx] > city + radius:
                return False
        return True
    
    left, right = 0, 2 * 10**9
    answer = right
    
    while left <= right:
        mid = (left + right) // 2
        if can_cover(mid):
            answer = mid
            right = mid - 1
        else:
            left = mid + 1
    
    return answer

if __name__ == "__main__":
    n, m = map(int, input().split())
    cities = list(map(int, input().split()))
    towers = list(map(int, input().split()))
    result = min_radius(n, m, cities, towers)
    print(result)

