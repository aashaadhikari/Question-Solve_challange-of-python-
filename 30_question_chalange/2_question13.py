"""
Question: Write a program that accepts a sentence and calculate the number of letters and 
digits. Suppose the following input is supplied to the program: hello world! 123 Then, the 
output should be: LETTERS 10 DIGITS 3

Hints: In case of input data being supplied to the question, it should be assumed to be a 
console input.
"""
word = "hello world! 123"

countL = 0
countD = 0

for i in word:
    if i.isalpha():
        countL+=1
    elif i.isdigit():
        countD+=1

print("Letter",countL)
print("DIGIT", countD)