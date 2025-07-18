def solve_maximum_xor_subarray(n, arr):
    """
    Find maximum XOR of any subarray.
    Uses trie data structure for efficient prefix XOR queries.
    """
    class TrieNode:
        def __init__(self):
            self.children = [None, None]
    
    class Trie:
        def __init__(self):
            self.root = TrieNode()
        
        def insert(self, num):
            node = self.root
            for i in range(31, -1, -1):
                bit = (num >> i) & 1
                if node.children[bit] is None:
                    node.children[bit] = TrieNode()
                node = node.children[bit]
        
        def query(self, num):
            node = self.root
            result = 0
            for i in range(31, -1, -1):
                bit = (num >> i) & 1
                desired_bit = 1 - bit
                
                if node.children[desired_bit] is not None:
                    result |= (1 << i)
                    node = node.children[desired_bit]
                else:
                    node = node.children[bit]
            
            return result
    
    # Calculate prefix XOR
    prefix_xor = [0] * (n + 1)
    for i in range(n):
        prefix_xor[i + 1] = prefix_xor[i] ^ arr[i]
    
    trie = Trie()
    trie.insert(0)  # Insert 0 for subarrays starting from beginning
    
    max_xor = 0
    for i in range(1, n + 1):
        # Query maximum XOR with current prefix
        current_max = trie.query(prefix_xor[i])
        max_xor = max(max_xor, current_max)
        
        # Insert current prefix XOR
        trie.insert(prefix_xor[i])
    
    return max_xor

if __name__ == "__main__":
    n = int(input())
    arr = list(map(int, input().split()))
    result = solve_maximum_xor_subarray(n, arr)
    print(result)

