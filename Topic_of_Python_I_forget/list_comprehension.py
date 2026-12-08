"""
# normal program

number = [1,2,3,4,5,6,7,8,9]

new_list = []

for i in number:
    if i % 2 == 0:
        new_list.append(i)

print(new_list)

"""

"""

when it when there is only if condition.
The Syntax
newlist = [expression for item in iterable if condition == True]

OR 

new_list = [output for loop if condition]

Iterable
The iterable can be any iterable object, like a list, tuple, set etc.


"""
"""
#  use list comprehension:
number = [1,2,3,4,5,6,7,8,9]

new_list = [numb for numb in number if numb%2==0]

print(new_list)

"""

# for if else
number = [1,2,3,4,5,6,7,8,9]

new_list = [ "Even" if numb%2==0 else "odd"  for numb in number ]

print(new_list)