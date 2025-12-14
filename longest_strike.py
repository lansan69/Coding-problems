for _ in range(int(input())):
    n,k = map(int, input().split())
    a = list(map(int,input().split()))
    a.sort()

    suitable = []
    element = a[0]
    count = 1
    for e in a[1:]:
        if e == element:
            count+=1
        else:
            if count >= k:
                suitable.append(element)
            element = e
            count = 1
    if count >= k:
        suitable.append(element)
    
    res = -1
    if suitable:
        aux_l, aux_r = suitable[0], suitable[0]
        l,r = aux_l, aux_r

        if(len(suitable) == 1):
            print(l, r)
        else: 
            for e in suitable[1:]:
                if e == aux_r+1:
                    aux_r = e
                else:
                    if (aux_r-aux_l) > res:
                        res = aux_r - aux_l
                        l = aux_l
                        r = aux_r
                    aux_l = e
                    aux_r = e

            if (aux_r-aux_l) > res:
                res = aux_r - aux_l
                l = aux_l
                r = aux_r
            print(l, r)
    else:
        print("-1")