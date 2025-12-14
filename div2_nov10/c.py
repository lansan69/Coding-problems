for _ in range(int(input())):
    n = int(input())
    a = list(map(int,input().split()))
    a.sort()

    res = ""
    done = False

    for i in range(n-1):
        if not done:
            if i%2==1:
                if a[i]!=a[i+1]:
                    res="NO"
                
    res = "YES" if res == "" else "NO"
    print(res)