def matrixmul(a:list[list[int|float]],
              b:list[list[int|float]])-> list[list[int|float]]:
    
    if len(a) == 0 or len(b) == 0 or len(a[0]) != len(b):
        return -1
    result = [
            [sum (a[k][i]*b[i][j] for i in range(len(b)))
                for j in range(len(b[0]))
            ]
            for k in range(len(a))
    ]
    return result
    # return c