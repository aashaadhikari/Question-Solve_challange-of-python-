"""
A function in Python is a block of reusable code that performs a particular task.


imagine you have to perform the same task 10 times. Instead of writing the same code 10 times,
you can write it once inside a function and use it whenever you need it.

EXAMPLE:

def add(): # create funcation
    a=10
    b= 20
    print(a+b)

add()
add()
add()

"""
def add(a, b):
    # a=10
    # b= 20
    return(a+b)

obj = add(2,5)
print(obj)
