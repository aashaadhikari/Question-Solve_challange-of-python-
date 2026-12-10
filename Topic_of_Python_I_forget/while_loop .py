"""
A Python while loop repeatedly executes a block of code as long as a specified 
condition remains True. 

While loop is used in such place where user don't know how many time contition will appear.

while (True):
    main()
    sleep(600)

"""
"""
labour_name = ["seema", "durga", "shishir", "aasha"]

iter_variable = 0

while(iter_variable < 4):
    print(labour_name[iter_variable])
    iter_variable = iter_variable+1
"""
import time

labour_name = ["seema", "durga", "shishir", "aasha"]

iter_variable = len(labour_name)-1

while(iter_variable >= 0):
    print(labour_name[iter_variable])
    time.sleep(5)
    iter_variable = iter_variable-1

