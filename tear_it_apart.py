#mewheniseearulhiiarul
#010010001100000000000 -> original
#010101000000
#010101000
#0101010
#111 -> 4

#steps to solve for each block of letter:
#1: divide the string in '1' and '0'
#2: check the largest block of 0's
#3: calculate the number of operations to eliminate it

#0 -> 1
#00 -> 2
#000 -> 2
#0000 -> 3
#00000 -> 3
#000000 -> 3
#0000000 -> 3 -1-> 000 -2-> 0 -3-> -
#00000000 -> 4c-1-> 0000 -2-> 00 -3-> 0 -4-> -


for _ in range(int(input())):
    s = input()
    i = 97
    result = 1000000
    while i<=122:
        array = []
        element = chr(i)
        array = s.split(element)
        array = [e for e in array if e]

        if not array:
            result = 0
            break
        max = 0

        for e in array:
            if len(e) > max:
                max = len(e)
        
        n_ops = 0
        while True:
            if max == 1:
                n_ops+=1
                break
            elif max == 2 or max ==3:
                n_ops += 2
                break
            elif max == 4 or max == 5 or max == 6 or max == 7:
                n_ops += 3
                break
            else:
                max = max // 2
                n_ops+=1

        result = min(result, n_ops)
        i+=1
    print(result)