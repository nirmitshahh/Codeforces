def solve_random_events(n, m, arr, events):
    """
    Calculate probability of array being sorted after m random events.
    Events can sort prefix of array with given probability.
    """
    # Find the largest index where array is not sorted
    last_unsorted = -1
    for i in range(n - 1, -1, -1):
        if arr[i] != i + 1:
            last_unsorted = i
            break
    
    # If already sorted, probability is 1
    if last_unsorted == -1:
        return 1.0
    
    # Calculate probability that at least one event fixes the unsorted part
    prob_not_sorted = 1.0
    for r, p in events:
        if r > last_unsorted:
            prob_not_sorted *= (1.0 - p)
    
    return 1.0 - prob_not_sorted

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
        
        arr = list(map(int, data[idx:idx + n]))
        idx += n
        
        events = []
        for i in range(m):
            r = int(data[idx])
            p = float(data[idx + 1])
            idx += 2
            events.append((r, p))
        
        result = solve_random_events(n, m, arr, events)
        print(f"{result:.6f}")

