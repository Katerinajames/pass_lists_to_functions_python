
---

# list_modification.py

A Python program that modifies a list inside a function and shows that the change remains outside the function.

### How It Works

The `list_modification()` function adds 10 to every element of the list using its index. Because lists are mutable, the function changes the original list, not a copy, so `[1, 2, 3, 4]` becomes `[11, 12, 13, 14]` after the call. The program then adds 100 to the first element with `numbers[0] += 100`, changing it from 11 to 111.

### Features

- Function that modifies a list
- Mutable objects passed to functions
- Looping with `for i in range(len(numbers))` to change elements
- Looping with `for item in numbers` to print elements
- Updating an element with `+=`

### How to Run

```bash
python list_modification.py
```

### Expected Output

```
Print list without modification
1
2
3
4
Print list after modification
11
12
13
14
Print the first element of the list before modification
11
Print the first element of the list after modification
111
```
