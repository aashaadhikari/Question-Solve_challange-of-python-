"""
Dictionary is a data structure that stores information in key-value pairs.

what is the use case in real time:
- No SQl = key values
-  Api responce in jason format
how to creat:
= {}{"key" : value}
how to update:
variable[key] = value


how to iterate:

"""
"""how to iterate:"""
labour_with_cost = {"seema":500, "aasha": 400, "nirjala": 700}

labour_with_cost["sujita"] = 1000

# print(labour_with_cost.keys())
# print(labour_with_cost.values())
# print(labour_with_cost.items())
# print(labour_with_cost)

for key in labour_with_cost:
    print(key, labour_with_cost[key])

for key, value in labour_with_cost.items():
    print(key, value)