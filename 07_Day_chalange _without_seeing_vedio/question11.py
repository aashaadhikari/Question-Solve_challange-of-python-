"""
Question: Write a program which accepts a sequence of comma separated 4 digit binary numbers
 as its input and then check whether they are divisible by 5 or not. The numbers that are 
 divisible by 5 are to be printed in a comma separated sequence. Example: 0100,0011,1010,1001 
 Then the output should be: 1010 Notes: Assume the data is input by console.

Hints: In case of input data being supplied to the question, it should be assumed to be a 
console input.
"""

# number = "0100, 0011, 1010, 1001"
number = input("Enter binary numbers separated by commas: ")

numbers = number.split(",")

number2= []

for i in numbers:
    intp = int(i,2)
    if intp % 5 == 0:
        number2.append(i)

print(','.join(number2))

