"""
Question1: Write a program which will find all such numbers which are divisible by 7 but are not a multiple of 5, 
between 2000 and 3200 (both included). The numbers obtained should be printed in a comma-separated sequence on a 
single line.
"""

a = int(input("Enter the number: "))
b = int(input("Enter the second number: "))

# list_l = []
# for i in range(a, b+1):
#     if i%7 == 0:
#         list_l.append(i)
# for char in list_l:
#     if char % 5 != 0:

list = []
for i in range(a, b+1):
    if (i%7 == 0) & (i%5 != 0):
        list.append(i)
        
print(list)

"""
','.join(l) is used to combine 
multiple strings from a list into one string, with a comma (,) between each element.


Example
l = ["apple", "banana", "mango"]
result = ','.join(l)
print(result)


Output:
apple,banana,mango


Part	           Meaning
','	                What you want between elements
.join()	            Combines elements
l	               The list you want to combine

"""

    
    