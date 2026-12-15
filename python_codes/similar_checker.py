a = [1, 2, 3]
b = [1, 2, 3]

print(a == b)
print(a is b)
print(id(a))
print(id(b))

print("------------------To change it as equal--------------------")

x = [1,2,3]
y = x

print(x == y)
print(x is y)
print(id(x))
print(id(y))
print(id(x) == id(y))
