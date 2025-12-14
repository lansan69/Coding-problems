for _ in range(int(input())):
    n = int(input())
    a = [int(e) for e in input()]
    number_2 = a.count(2)
    valid = False

    if(number_2 == 0 or number_2 >2):
        valid = True

    if valid:
        print("YES")
        #llenado de matriz
        matrix = []
        for i in range(n):
            row = []
            for j in range(n):
                if i == j:
                    row.append("X")
                elif a[i] == 1:
                    row.append("=")
                elif a[j] == 1:
                    row.append("=")
                else:
                    row.append(" ")
            matrix.append(row)
        for i in range(n):
            if a[i] == 2:
                bandera = True
                for j in range(n):
                    if matrix[i][j] == ' ' and bandera:
                        matrix[i][j] = '+'
                        matrix[j][i] = '-'
                        bandera = False
                    elif matrix[i][j] == ' ':
                        matrix[i][j] = '-'
                        matrix[j][i] = '+'
        for e in matrix:
            print("".join(e))
    else:
    
        print("NO")


