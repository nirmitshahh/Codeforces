def count_valid_subsequences(s):
    """
    Count valid subsequences following specific rules.
    Uses dynamic programming with state tracking.
    """
    MOD = 10**9 + 7
    n = len(s)
    
    # Count sequences ending with 'a' and sequences ending with 'ab'
    count_a = 0
    count_ab = 0
    
    for char in s:
        if char == 'a':
            # Can start new sequence or extend existing a sequences
            count_a = (count_a * 2 + 1) % MOD
        elif char == 'b':
            # Can extend sequences ending with 'a' to form 'ab'
            count_ab = (count_ab + count_a) % MOD
    
    return count_ab % MOD

if __name__ == "__main__":
    s = input().strip()
    result = count_valid_subsequences(s)
    print(result)

