for _ in range(int(input())):
    n = int(input())
    a = list(map(int,input().split()))

    i = n-2
    sml = a[n-1]
    res = 0
    while i >= 0 :
        if a[i] <= sml:
            sml = a[i]
        else:
            res+=1
        i-=1
    print(res)

