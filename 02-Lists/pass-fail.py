marks = [72, 35, 90, 48, 22, 65]
passed = []
fail = []

for n in marks:
    if n>=40:
        passed.append(n)
    else:
        fail.append(n)
print (passed,len(passed))
print (fail,len(fail))

numbers =[]
if len(numbers)==0:
    print("empty list")
else:
    largest = numbers[0]
    for n in numbers:
        if(largest<=n):
            largest = n
    print(largest)