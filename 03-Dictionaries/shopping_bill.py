prices = {"milk": 3, "bread": 2, "eggs": 5}
cart = ["milk", "eggs", "milk", "chocolate"]

total =0
#print (prices.get("chocolate")) #gives None if an item is not there
for item in cart:
    if(prices.get(item) is None): #a missing item is None, not NULL, 0 and '/0'
        print ("Item missing, not billing",item)
    else:
        total = total + prices[item]

print ("total:",total)