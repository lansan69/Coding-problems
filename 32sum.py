for _ in range(int(input())):
    n = int(input())
    array = list(map(int, input().split()))
    array = [element%10 for element in array]
    array.sort()

    repeated = 0
    current = array[0]
    aux = [array[0]]
    for e in array[1:]:
        if e == current:
            if repeated < 2:
                aux.append(e)
                repeated+=1
        else:
            current = e
            repeated = 0
            aux.append(e)
    
    has3 = False

    for i in range(len(aux)):
        for j in range(i + 1, len(aux)):
            for k in range(j + 1, len(aux)):
                sum = aux[i] + aux[j] + aux[k]
                if sum % 10 == 3:
                    has3 = True
                    break
            if has3:
                break
        if has3:
            break

    print("YES") if has3 else print("NO")