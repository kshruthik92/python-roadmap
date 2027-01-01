fruits = ["apple", "mango", "apple", "banana", "mango", "apple"]

count_fruits = {} #empty dictionary is stored like this in python
for fruit in fruits:
    count_fruits[fruit]=count_fruits.get(fruit,0)+1

for fruit,count in count_fruits.items():
    print (fruit,count_fruits[fruit])

print (count_fruits.get("grape",0))
for f in fruits:
    print (f)
