def max_substring_length(n, k, s):
    """
    Find the maximum length of substring with at most k character changes.
    Uses sliding window technique to check both 'a' and 'b' cases.
    """
    def get_max_length(target_char):
        max_len = 0
        left = 0
        change_count = 0
        
        for right in range(n):
            if s[right] != target_char:
                change_count += 1
            
            while change_count > k:
                if s[left] != target_char:
                    change_count -= 1
                left += 1
            
            max_len = max(max_len, right - left + 1)
        
        return max_len
    
    result_a = get_max_length('a')
    result_b = get_max_length('b')
    
    return max(result_a, result_b)

if __name__ == "__main__":
    n, k = map(int, input().split())
    s = input().strip()
    result = max_substring_length(n, k, s)
    print(result)

