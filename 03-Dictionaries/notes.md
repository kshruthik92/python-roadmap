# Program 1: count_fruits.py
count_fruits = {} #empty dictionary is stored like this in python
for fruit in fruits:
    count_fruits[fruit]=count_fruits.get(fruit,0)+1

for fruit,count in count_fruits.items():
    print (fruit,count_fruits[fruit])

**Learning**: 1. Initialise a dictionary using count_fruits = {} use angular brackets 2.to find if fruit f is in count_fruits, count_fruits[f], use square brackets [], not () 3. if you need two variables in for loop, like for fruit,count, it gets initialised to the dictionary pair. you do not need 2 forloops 4. count_fruits.items() will return the whole dictionary in (key,value) pair

# Program 2: shopping_bill.py
total = 0
for item in cart:
    if prices.get(item) is None:
        print("Item missing, not billing", item)
    else:
        total = total + prices[item]

print("total:", total)

**Learning**:
1. prices.get(item) gives None (not 0) when the item is not in the dictionary.
2. prices[item] crashes with a KeyError when the item is missing, so check first.
3. None means "no value here", like a blank line on a form. It is not the same as 0 or "". It is similar to NULL.
4. Check for it with `is None`.
5. Block comment in VS Code: select the lines and press Cmd + /