def solve_lcs(n, m, s1, s2):
    """
    Find longest common subsequence with constraints.
    Uses dynamic programming with optimization.
    """
    # Standard LCS DP
    dp = [[0] * (m + 1) for _ in range(n + 1)]
    
    for i in range(1, n + 1):
        for j in range(1, m + 1):
            if s1[i - 1] == s2[j - 1]:
                dp[i][j] = dp[i - 1][j - 1] + 1
            else:
                dp[i][j] = max(dp[i - 1][j], dp[i][j - 1])
    
    return dp[n][m]

def solve_lcs_with_queries(n, m, s1, s2, queries):
    """
    Handle LCS queries with substring constraints.
    """
    results = []
    base_lcs = solve_lcs(n, m, s1, s2)
    
    for query in queries:
        l1, r1, l2, r2 = query
        substr1 = s1[l1 - 1:r1]
        substr2 = s2[l2 - 1:r2]
        lcs_len = solve_lcs(len(substr1), len(substr2), substr1, substr2)
        results.append(lcs_len)
    
    return results

if __name__ == "__main__":
    s1 = input().strip()
    s2 = input().strip()
    q = int(input())
    queries = []
    for _ in range(q):
        l1, r1, l2, r2 = map(int, input().split())
        queries.append((l1, r1, l2, r2))
    
    results = solve_lcs_with_queries(len(s1), len(s2), s1, s2, queries)
    for result in results:
        print(result)

