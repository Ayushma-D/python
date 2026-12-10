import math
pi = 3 #A 'global' variable
print("Global pi =", pi)

def myfunction():
    pi = 4 #A local variable 
    print("Pi in myfunc =",pi)
    
    myfunction()
    
    print("Global pi = ", pi)
    print("Math pi= ", math.pi)
    
    
x = 10
def blah():
    global x
    print("In blah, x=", x)
    x = 20
    
    print("Initially, x=", x)
    blah()
    print("Post-blah, x =", x)
    
    
max(1, 2, 3, -34,453, 22) #435
def our_max(first, *rest):
        biggest = first
        for value in rest:
            if value > biggest:
                biggest = value
                return biggest
            our_max(5, 4, 3, 2, 43, 2)
            print("Our max is ", our_max(5, 4, 3, 2, 43, 2))