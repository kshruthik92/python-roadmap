# Program 1: safe_total.py

## What the program does
Adds up the numbers in a list of text values, and reports the ones that are not numbers.

```python
for value in values:
    try:
        number = int(value)
        total = total + number
    except ValueError:
        print(value, " is not number")
print(total)
```

Total printed: 35 (10 + 20 + 5)

## What I learned
1. `int("10")` turns text into a number.
2. `int("abc")` and `int("")` raise a `ValueError`.
3. Put the risky code inside `try`. If it fails, Python jumps to `except` instead of crashing.
4. Because `try` is inside the loop, one bad value is skipped and the loop carries on.
5. Catching `ValueError` by name means other mistakes still show up.

## Everyday example
It is like counting coins and finding a button: you put the button aside and keep counting.
