from doctest import run_docstring_examples

e="hello'cat'world"
print(e)

f='hello"dog" world'
print(f)

g='hello python'
print(g)
print(len(g))

print(g.count('h'))
print(g.index('h'))
#print(g.count(z))

h='bangalorea'
print(h)
print(h.index('n'))
print(h.index('r'))
print(h[3])
print(h[3:5])
print(h[-4])

#rindex
print(h.rindex('a'))

#index slicing
print(h.[::-2])
print(h[::-2])

i='hello'
#i[0]=('m')
#print(i)



