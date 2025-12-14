for _ in range(int(input())):
    n = int(input())
    a = list(map(int, input().split()))

    mx = max(a)
    ans = [ 'a' * (mx + 1) ] * (n + 1)

    for i, x in enumerate(a):
        #check the element that follows the last necessary for makinf the lcp
        dif = 'a' if ans[i][x] == 'b' else 'b'
        ans[i+1] = ans[i][:x] + dif + ans[i][(x+1):]
    print("\n".join(ans))