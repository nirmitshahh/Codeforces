def solve_inversion_count(n, arr):
    """
    Count inversions in array efficiently.
    Uses merge sort with inversion counting.
    """
    def merge_and_count(left, right):
        merged = []
        inversions = 0
        i = j = 0
        
        while i < len(left) and j < len(right):
            if left[i] <= right[j]:
                merged.append(left[i])
                i += 1
            else:
                merged.append(right[j])
                inversions += len(left) - i
                j += 1
        
        merged.extend(left[i:])
        merged.extend(right[j:])
        return merged, inversions
    
    def merge_sort_count(arr):
        if len(arr) <= 1:
            return arr, 0
        
        mid = len(arr) // 2
        left, left_inv = merge_sort_count(arr[:mid])
        right, right_inv = merge_sort_count(arr[mid:])
        merged, merge_inv = merge_and_count(left, right)
        
        return merged, left_inv + right_inv + merge_inv
    
    _, count = merge_sort_count(arr)
    return count

if __name__ == "__main__":
    n = int(input())
    arr = list(map(int, input().split()))
    result = solve_inversion_count(n, arr)
    print(result)

