"""
Given a string s, composed of different combinations of '(' , ')', '{', '}', '[', ']'. Determine whether the Expression is balanced or not.
An expression is balanced if:

Each opening bracket has a corresponding closing bracket of the same type.
Opening brackets must be closed in the correct order.
"""

s = "[{()}]"

stack = []

brackets = {
    ')': '(',
    '}': '{',
    ']': '['
}


open = "[{("

for char in s:
    if char in open:
      stack.append(char) 
    else:
        if not stack:
          print(False)
          break
        last = stack.pop()
        

        if last!= brackets[char]:
           print(False)
           break
else:
    if len(stack) == 0:
      print(True)
    else:
       print(False)


"""
Given a string s, implement a function encode that performs run-length encoding on the string. Run-length encoding is a form of compression where consecutive occurrences of the same character are replaced by the character followed by the count of its occurrences.
"""

s = "aaaabbbccc"

dic = {}
string = ""

for char in s:
    if char in dic:
        dic[char] += 1
    else:
        dic[char] = 1
print(dic)



for char1 in dic:
    print(char1)
    # print(dic[char1])
    if char1 in dic:
        string += char1 +str(dic[char1]) 
print(string)






      
       
           
