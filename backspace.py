def solve_backspace(s, t):
    """
    Check if string t can be obtained from string s using backspace operations.
    Process from right to left, simulating backspace behavior.
    """
    i = len(s) - 1
    j = len(t) - 1
    skip = 0
    
    while i >= 0:
        if skip > 0:
            skip -= 1
            i -= 1
            continue
        
        if s[i] == '#':
            skip += 1
            i -= 1
            continue
        
        if j >= 0 and s[i] == t[j]:
            j -= 1
            i -= 1
        else:
            i -= 1
    
    while i >= 0 and skip > 0:
        if s[i] == '#':
            skip += 1
        else:
            skip -= 1
        i -= 1
    
    return j < 0

if __name__ == "__main__":
    q = int(input())
    for _ in range(q):
        s = input().strip()
        t = input().strip()
        result = solve_backspace(s, t)
        print("YES" if result else "NO")

