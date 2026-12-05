max=(1,2,3,-34,453,33) 

def our_max(first, *rest):
    biggest = first
    for value in rest:
        if value > biggest:
            biggest = value
    return biggest

print("max=", our_max(*max))

def foo2(x,y=10,*z):
    print(x,y,z)

def foo(x=42):
    print(x)

foo(15)
foo()
