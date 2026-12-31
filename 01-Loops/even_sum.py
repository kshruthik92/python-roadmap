# Adds only even numbers in the list

numbers = [3,8,5,10,7,2]
total=0
for n in numbers:
    if n%2==0:
        total = total + n
print(total)