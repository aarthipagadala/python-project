#global methods
a=300
print('a values before the functions:',a)
def d3():
    a=400
    print('a values inside the function:',a)
    print('a values before the function:'global()[])
    d3()
    print('a values after the function:',a)







