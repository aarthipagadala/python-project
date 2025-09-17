# possible values are 0-9,a-f
print(hex(4))
print(hex(9))
print(hex(15))
print(hex(20))
print(hex(36))

# octal values
#they start with zero
#possible values is 0-7
print(oct(5))
print(oct(8))
print(oct(15))
print(oct(25))
print(0o6)
print(oct(0o7))

#list
#empty[]
a=[]
print(a)
print(len(a))
print(type(a))

b=[10,20,30,40,10,20,50,60]
print(b)
print(type(b))
print(len(b))

print(b.count(10))
print(b.count(20))
print(b.count(60))
print(b.count(200))

c=b.copy()
print(c)
print(type(c))
print(len(c))
b.clear()
print(b)
#append
e=[10,20,30,40]
e.append(100)
print(e)
e.append(200)
print(e)
#pop
e.pop()
e.pop()
e.pop()
print(e)
#Eg.
g=[10,20,30,40]
g.pop(0)
g.pop(-3)
print(g)
g.pop(100)
print(g)


v=[1,2,3,4,5]
v.remove(3)
print(v)








