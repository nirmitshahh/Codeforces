def solve_sweets_eating(n, m, sweets):
    """
    Find minimum total unpleasant value for eating k sweets.
    Uses sorting and prefix sums with daily penalty calculation.
    """
    sweets.sort()
    
    # Calculate prefix sums
    prefix = [0] * (n + 1)
    for i in range(n):
        prefix[i + 1] = prefix[i] + sweets[i]
    
    result = []
    
    for k in range(1, n + 1):
        total = 0
        days = 0
        index = k - 1
        
        while index >= 0:
            end = max(0, index - m + 1)
            segment_sum = prefix[index + 1] - prefix[end]
            total += segment_sum * days
            days += 1
            index = end - 1
        
        result.append(total)
    
    return result

if __name__ == "__main__":
    n, m = map(int, input().split())
    sweets = list(map(int, input().split()))
    results = solve_sweets_eating(n, m, sweets)
    print(' '.join(map(str, results)))

