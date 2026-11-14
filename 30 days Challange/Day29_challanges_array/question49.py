"""
Given an array arr of only 0's and 1's. The array is sorted in such a manner that all the 1's are placed first and then they are followed by all the 0's. Find the count of all the 0's.
"""

arr = [1,1,1,1,1,1,1,0,0,0]

# count = 0

# for char in arr:
#     if char == 0:
#         count+=1
# print(count)
ans =-1
start = 0
end = len(arr)+1

while(start <= end):
    mid = (start + end) // 2
    if arr[mid] == 1:
        start = mid +1
    else:
        ans = mid
        end = mid-1
print((len(arr) - ans))


"""
Given a sorted array arr[] with possibly some duplicates, find the first and last occurrences of an element x in the given array.
Note: If the number x is not found in the array then return both the indices as -1.
"""
arr = [1, 3, 5, 5, 5, 5, 67, 123, 125]
x = 7

i = 0
j = len(arr) - 1

first = -1
last = -1

while i <= j:
    if arr[i] == x and first == -1:
        first = i

    if arr[j] == x and last == -1:
        last = j

    i += 1
    j -= 1

print([first, last])

