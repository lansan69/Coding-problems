
for _ in range(int(input())):
    n = int(input())
    a = input()
    a = list(map(int,[e for e in a]))
    counter = 0
    i=1
 
    result = ""
    while i<n:
        if a[i] == 0:
            result+="-"
        else:
            if counter%2 == 0:
                result += "-"
            else:
                result += "+"
            counter+=1
        i+=1
    print(result)