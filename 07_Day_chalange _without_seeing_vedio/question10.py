"""
Question: Write a program that accepts a sequence of whitespace separated words as input 
and prints the words after removing all duplicate words and sorting them alphanumerically. 
Suppose the following input is supplied to the program: hello world and practice makes 
perfect and hello world again Then, the output should be: again and hello makes perfect
 practice world

Hints: In case of input data being supplied to the question, it should be assumed to be a 
console input. We use set container to remove duplicated data automatically and then use 
sorted() to sort the data.
"""

# word = "hello world and practice makes perfect and hello world again"
# words = word.split()

# resulr_word = ""
# sort_word = sorted(words)

# for i in sort_word:
#     if i not in resulr_word:
#         resulr_word += i

# print(resulr_word)


# result = " ".join(sort_word)

# print(result)



word = "hello world and practice makes perfect and hello world again"
words = word.split()

resulr_word = []
sort_word = sorted(words)

for i in sort_word:
    if i not in resulr_word:
        resulr_word.append(i)

print(" ".join(resulr_word))
