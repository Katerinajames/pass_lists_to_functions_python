
 def list_modification(numbers):
    for i in range(len(numbers)):
        numbers[i] = numbers[i] + 10

numbers = [1, 2, 3, 4]
print("Print list without modification")
for item in numbers:
    print(item)

list_modification(numbers)
print("Print list after modification")
for item in numbers:
    print(item)

print("Print the first element of the list before modification")
print(numbers[0])
numbers[0] += 100
print("Print the first element of the list after modification")
print(numbers[0])
	 
	 

	 
	 
	 
	 
