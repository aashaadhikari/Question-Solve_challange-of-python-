"""
Question: Write a program, which will find all such numbers between 1000 and 3000 (both included) such that each digit of the number
 is an even number. The numbers obtained should be printed in a comma-separated sequence on 
 a single line.

Hints: In case of input data being supplied to the question, it should be assumed to be a console input.
"""

a= int(input("Enter the first number: "))
b =int(input("Enter the second number: "))

value = []

for i in range(a, b+1):
    if i % 2 == 0:
        value.append(i)

print(','.join(map(str,value)))


"""
join() combines strings.
str() converts a value into a string.
map(str, value) converts every item in the list into a string.
"""
