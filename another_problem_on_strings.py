def count_substrings(s, k):
    """
    Count substrings with exactly k ones.
    Uses prefix sum and two-pointer technique.
    """
    n = len(s)
    prefix = [0] * (n + 1)
    
    for i in range(n):
        prefix[i + 1] = prefix[i] + (1 if s[i] == '1' else 0)
    
    count = 0
    
    # For each starting position, find valid ending positions
    for i in range(n):
        left = i
        right = n
        
        # Binary search for leftmost position with k ones
        lo, hi = i, n
        while lo < hi:
            mid = (lo + hi) // 2
            ones = prefix[mid + 1] - prefix[i]
            if ones < k:
                lo = mid + 1
            else:
                hi = mid
        
        if lo >= n:
            continue
        
        leftmost = lo
        
        # Binary search for rightmost position with k ones
        lo, hi = leftmost, n
        while lo < hi:
            mid = (lo + hi + 1) // 2
            ones = prefix[mid + 1] - prefix[i]
            if ones > k:
                hi = mid - 1
            else:
                lo = mid
        
        if lo < n and prefix[lo + 1] - prefix[i] == k:
            count += lo - leftmost + 1
    
    return count

if __name__ == "__main__":
    k = int(input())
    s = input().strip()
    result = count_substrings(s, k)
    print(result)

