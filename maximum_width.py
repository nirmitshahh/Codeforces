def maximum_width(s, t):
    """
    Find maximum width of subsequence matching in string s and t.
    Uses greedy approach with leftmost and rightmost matching positions.
    """
    n = len(s)
    m = len(t)
    
    # Find leftmost positions for each character in t
    left_pos = [0] * m
    pos = 0
    for i in range(m):
        while pos < n and s[pos] != t[i]:
            pos += 1
        left_pos[i] = pos
        pos += 1
    
    # Find rightmost positions for each character in t (reversed)
    right_pos = [0] * m
    pos = n - 1
    for i in range(m - 1, -1, -1):
        while pos >= 0 and s[pos] != t[i]:
            pos -= 1
        right_pos[i] = pos
        pos -= 1
    
    # Calculate maximum width
    max_width = 0
    for i in range(m - 1):
        max_width = max(max_width, right_pos[i + 1] - left_pos[i])
    
    return max_width

if __name__ == "__main__":
    n, m = map(int, input().split())
    s = input().strip()
    t = input().strip()
    result = maximum_width(s, t)
    print(result)

