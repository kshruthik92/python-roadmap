# Program 1: find_largest.py

## What the program does
- `find_largest(numbers)` returns the biggest number in a list.
- `double(n)` prints n * 2 and also returns it.

```python
def find_largest(numbers):
    if len(numbers) == 0:
        return None
    else:
        largest = numbers[0]
        for number in numbers:
            if number > largest:
                largest = number
        return largest
```

## What I learned
1. A function is created with `def name(input):` and runs only when it is called.
2. `return` sends a value back to the caller. `print` only shows it on the screen.
3. Because `double` returns a value, I can use it later: `result + 10` gives 20.
4. Start `largest` with `numbers[0]`, not 0. With all negative numbers, 0 would give the wrong answer.
5. Return `None` for an empty list, because there is no largest number.
6. Using a variable that has no value is actually None

## Everyday example
A function is like a juicer: you put fruit in and get juice back.
`return` hands you the glass. `print` only shows you a picture of the juice.
