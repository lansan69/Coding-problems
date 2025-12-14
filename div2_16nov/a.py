for _ in range(int(input())):
    n = int(input())
    a = input()

    toChange = a[-1]
    count = 0

    for e in a:
        if e != toChange:
            count+=1
    
    print(count)