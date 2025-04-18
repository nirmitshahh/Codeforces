def solve_add_one(n, m):
    """
    Count digits after adding 1 to n, m times.
    Uses dynamic programming with digit tracking.
    """
    MOD = 10**9 + 7
    
    # DP: dp[i][j] = count of digit j after i operations starting from single digit
    # But we need to track count of each digit (0-9) separately
    
    # For a single digit d, calculate result after m operations
    def count_for_digit(d, m):
        # Count occurrences of each digit (0-9)
        count = [0] * 10
        count[d] = 1
        
        for _ in range(m):
            new_count = [0] * 10
            for digit in range(10):
                if digit < 9:
                    new_count[digit + 1] = (new_count[digit + 1] + count[digit]) % MOD
                else:
                    new_count[0] = (new_count[0] + count[9]) % MOD
                    new_count[1] = (new_count[1] + count[9]) % MOD
            count = new_count
        
        return sum(count) % MOD
    
    total = 0
    for digit_char in str(n):
        digit = int(digit_char)
        total = (total + count_for_digit(digit, m)) % MOD
    
    return total

if __name__ == "__main__":
    import sys
    input = sys.stdin.read
    data = input().split()
    
    t = int(data[0])
    idx = 1
    
    for _ in range(t):
        n = int(data[idx])
        m = int(data[idx + 1])
        idx += 2
        result = solve_add_one(n, m)
        print(result)

