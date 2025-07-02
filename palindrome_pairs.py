def solve_palindrome_pairs(n, strings):
    """
    Count pairs of strings that form palindrome when concatenated.
    Uses string hashing and reverse lookup.
    """
    def is_palindrome(s):
        return s == s[::-1]
    
    def reverse_string(s):
        return s[::-1]
    
    # Create map of strings to indices
    string_map = {}
    for i, s in enumerate(strings):
        if s not in string_map:
            string_map[s] = []
        string_map[s].append(i)
    
    count = 0
    used_pairs = set()
    
    for i, s1 in enumerate(strings):
        rev_s1 = reverse_string(s1)
        
        # Check if reverse exists
        if rev_s1 in string_map:
            for j in string_map[rev_s1]:
                if i != j:
                    pair = tuple(sorted([i, j]))
                    if pair not in used_pairs:
                        used_pairs.add(pair)
                        count += 1
        
        # Check all possible splits
        for split in range(len(s1)):
            prefix = s1[:split]
            suffix = s1[split:]
            
            if is_palindrome(prefix):
                rev_suffix = reverse_string(suffix)
                if rev_suffix in string_map:
                    for j in string_map[rev_suffix]:
                        if i != j:
                            pair = tuple(sorted([i, j]))
                            if pair not in used_pairs:
                                used_pairs.add(pair)
                                count += 1
            
            if is_palindrome(suffix):
                rev_prefix = reverse_string(prefix)
                if rev_prefix in string_map:
                    for j in string_map[rev_prefix]:
                        if i != j:
                            pair = tuple(sorted([i, j]))
                            if pair not in used_pairs:
                                used_pairs.add(pair)
                                count += 1
    
    return count

if __name__ == "__main__":
    n = int(input())
    strings = [input().strip() for _ in range(n)]
    result = solve_palindrome_pairs(n, strings)
    print(result)

