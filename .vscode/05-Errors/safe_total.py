values = ["10", "20", "abc", "5", ""]


def valid_total(values,total):
    invalid_numbers = 0
    for value in values:

        try:
            number = int(value)
            total = total + number
        except ValueError:
            invalid_numbers = invalid_numbers+1
            print (value," is not number")

    print (total,invalid_numbers)

total = 0
valid_total(values,total)
