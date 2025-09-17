#empty set
a=set()
print(a)
print(type(a))

b={10,20,10.5,'hello',True,56+7j}
print(b)

c={10,20,30,40,10,20,50}
print(c)
print(len(c))

d={10,20,30,40}
d.clear()
print(d)

d.add(100)
d.add(5)
print(d)


#update
x={10,20,30,40,10}
x.update([1,2,3,4,1,1,2])
print(x)

#remove
x.remove(20)
print(x)

#discard
x.discard(10)
x.discard(4)
x.discard(40)
print(x)


z={10,20,30,40}
#z.remove(100)
#print(z)

a=z.copy()
print(a)

x={1,2,5,7,9,3}
x.pop()
#print(x)


a={10,20,30,40,50}
b={10,20,60,70,80}
print(a.union(b))

x={1,2,3,10}
y={1,2,3,4,5,6,7}
print(x.issubset(y))
print(y.issubset(x))

print(x.difference(y))
print(y.difference(x))

a={1,2,3,4}
b={10,20,30,40}
print(a.isdisjoint(b))

#frozen set
x={10,20,30,40,10}
y=frozenset(x)
print(y)
print(x.issubset(y))
print(type(y))
print(len(y))

a=[10,20,30,40]
b=frozenset(a)
print(b)




