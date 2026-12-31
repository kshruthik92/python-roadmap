numbers = [-5,-2,-9]
if(len(numbers)==0):
    print("list empty")
else:
    largest = numbers[0]
    for n in numbers:
        if n > largest:
            largest = n
    print(largest)