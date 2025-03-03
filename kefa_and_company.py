def max_friendship_factor(n, d, friends):
    """
    Find maximum friendship factor for Kefa's company.
    Friends must have money difference less than d.
    Uses two pointers with sorting.
    """
    friends.sort(key=lambda x: x[0])
    
    max_factor = 0
    current_factor = 0
    left = 0
    
    for right in range(n):
        money_right, factor_right = friends[right]
        current_factor += factor_right
        
        while friends[right][0] - friends[left][0] >= d:
            current_factor -= friends[left][1]
            left += 1
        
        max_factor = max(max_factor, current_factor)
    
    return max_factor

if __name__ == "__main__":
    n, d = map(int, input().split())
    friends = []
    for _ in range(n):
        m, s = map(int, input().split())
        friends.append((m, s))
    
    result = max_friendship_factor(n, d, friends)
    print(result)

