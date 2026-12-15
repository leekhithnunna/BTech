'''
LEGB
Local, Enclosing, Global, Built-in
'''

# Loop to define 'x' in the global scope
for a in range(2):
    x = 'global {}'.format(a)  # 'x' is a global variable

def outer():
    # x = 'outer x'  # Uncommenting this would make 'x' in the enclosing scope of 'outer'

    # Loop to define 'x' in the enclosing scope
    for b in range(3):
        x = 'outer {}'.format(b)  # 'x' is in the enclosing scope for 'inner'

    def inner():
        # x = 'inner x'  # Uncommenting this would make 'x' a local variable in 'inner'
        
        # Loop to define 'x' in the local scope
        for c in range(4):
            x = 'inner {}'.format(c)  # 'x' is local to this loop in 'inner'
        
        # 'c' is local to 'inner'
        # 'b' is from the enclosing scope (loop in 'outer')
        # 'a' is from the global scope
        print(x)  # Prints the last value of 'x' from the loop in 'inner'
        print(a, b, c)  # Prints the values of 'a', 'b', and 'c'

    inner()
    # 'x' is from the enclosing scope (loop in 'outer')
    # 'a' and 'b' are from the global and enclosing scopes respectively
    print(x)  # Prints the last value of 'x' from the loop in 'outer'
    print(a, b)  # Prints the values of 'a' and 'b'

outer()

# 'x' is from the global scope
# 'a' is from the global scope
print(x)  # Prints the last value of 'x' from the loop in the global scope
print(a)  # Prints the value of 'a' from the global scope
