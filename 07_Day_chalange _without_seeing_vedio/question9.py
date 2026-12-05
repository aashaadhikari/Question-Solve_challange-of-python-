""""
Question£º Write a program that accepts sequence of lines as input and prints the lines after making all characters in the sentence capitalized. Suppose the following input is supplied to the program: Hello world Practice makes perfect Then, the output should be: HELLO WORLD PRACTICE MAKES PERFECT

Hints: In case of input data being supplied to the question, it should be assumed to be a console input.
"""

line = "Hello world Practice makes perfect"


output = input.upper()

print(output)



"""
line = "Hello world Practice makes perfect"
word = line.split(" ")

lines1 = []

# output = input.upper()

# print(output)

for i in word:
    word1 = i[0].upper() + i[1:]
    lines1.append(word1)
    
print(lines1)
"""