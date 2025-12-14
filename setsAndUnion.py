#Sets and union
# url : https: // codeforces.com/contest/1882/problem/B
import sys

input = sys.stdin.readline

def solve():
    t = int(input().strip())
    for _ in range(t):
        n = int(input().strip())
        sets = []
        total_union = set()

        for _ in range(n):
            parts = list(map(int, input().split()))
            k = parts[0]
            s = set(parts[1:1+k])
            sets.append(s)
            total_union |= s

        # If total_union is empty (shouldn't happen because k_i >= 1), answer is 0
        ans = 0

        # Only iterate elements that actually appear in the total union
        for x in total_union:
            union_without_x = set()
            for s in sets:
                if x not in s:
                    union_without_x |= s
            ans = max(ans, len(union_without_x))

        print(ans)

if __name__ == "__main__":
    solve()
