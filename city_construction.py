def solve():
    t = int(input())
    for _ in range(t):
        n = int(input())
        a = list(map(int, input().split()))
        a.sort()
        
        # Count frequency of each element
        from collections import Counter
        freq = Counter(a)
        
        # If all elements are the same
        if len(freq) == 1:
            print(n // 2)
            continue
        
        # Try all possible splits where left group <= a[i] and right group > a[i]
        prefix = 0
        max_edges = 0
        
        for val in sorted(freq.keys()):
            prefix += freq[val]
            left_size = prefix
            right_size = n - prefix
            
            edges = (left_size * (left_size - 1)) // 2 + (right_size * (right_size - 1)) // 2 + (left_size * right_size)
            max_edges = max(max_edges, edges)
        
        print(max_edges)

if __name__ == "__main__":
    solve()
    