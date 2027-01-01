numbers = [-9,-2,-3]

def find_largest(numbers):
    if len(numbers)==0:
        return None
    else:
        largest = numbers[0]
        for number in numbers:
            if(number>largest):
                largest = number
        return largest

def double(n):
    print(n * 2)
    return (n*2)

result = double(5)
print(result + 10)
print(find_largest(numbers))



