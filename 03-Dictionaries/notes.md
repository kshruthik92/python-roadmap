# Program 1: count_fruits.py
count_fruits = {} #empty dictionary is stored like this in python
for fruit in fruits:
    count_fruits[fruit]=count_fruits.get(fruit,0)+1

for fruit,count in count_fruits.items():
    print (fruit,count_fruits[fruit])

**Learning**: 1. Initialise a dictionary using count_fruits = {} use angular brackets 2.to find if fruit f is in count_fruits, count_fruits[f], use square brackets [], not () 3. if you need two variables in for loop, like for fruit,count, it gets initialised to the dictionary pair. you do not need 2 forloops 4. count_fruits.items() will return the whole dictionary in (key,value) pair