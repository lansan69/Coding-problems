for _ in range(int(input())):
    a,b,n = list(map(int,input().split()))
    
    if b <= a/n or b==a:
        print(1)
    else:
        print(2)