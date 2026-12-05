import math
pi = 3
print("Global pi=", pi)

def myfunc():
    pi =  4
    print("Local pi=", pi)

myfunc()
print("global pi=", pi) 
print("Math pi=", math.pi)


x=10
def blah():
    global x
    print("iN BLAH, x =", x)
    x=20
    
print("Before calling blah, x =", x)
print("Calling blah()")
blah()
print("After calling blah, x =", x)