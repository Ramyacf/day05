# Creating an array (list)

numbers = [10, 20, 30, 40, 50]

print("Array:", numbers)

# Accessing elements
print("First element:", numbers[0])

# Updating
numbers[2] = 35
print("Updated Array:", numbers)

# Adding an element
numbers.append(60)
print("After Append:", numbers)

# Removing an element
numbers.remove(20)
print("After Remove:", numbers)


class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class LinkedList:
    def __init__(self):
        self.head = None

    def insert(self, data):
        new_node = Node(data)

        if self.head is None:
            self.head = new_node
            return

        temp = self.head
        while temp.next:
            temp = temp.next

        temp.next = new_node

    def display(self):
        temp = self.head

        while temp:
            print(temp.data, end=" -> ")
            temp = temp.next

        print("None")


ll = LinkedList()

ll.insert(10)
ll.insert(20)
ll.insert(30)
ll.insert(40)

ll.display()


# Stack
stack = []

stack.append(10)
stack.append(20)
stack.append(30)

print(stack)

stack.pop()

print(stack)


# Queue
from collections import deque

queue = deque()

queue.append(10)
queue.append(20)
queue.append(30)

print(queue)

queue.popleft()

print(queue)


# Hash Map
student = {
    "Name": "Ramya",
    "Age": 21,
    "City": "Hubli"
}

print(student["Name"])


# Linear Search
numbers = [5, 8, 2, 7]

target = 7

for num in numbers:
    if num == target:
        print("Found")


# Binary Search
def binary_search(arr, target):
    low = 0
    high = len(arr) - 1

    while low <= high:
        mid = (low + high) // 2

        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            low = mid + 1
        else:
            high = mid - 1

    return -1

numbers = [2, 4, 6, 8, 10]

print(binary_search(numbers, 8))


# Bubble Sort
arr = [5, 3, 8, 2]

for i in range(len(arr)):
    for j in range(len(arr) - 1 - i):
        if arr[j] > arr[j + 1]:
            arr[j], arr[j + 1] = arr[j + 1], arr[j]

print(arr)


# Selection Sort
arr = [64, 25, 12, 22, 11]

n = len(arr)

for i in range(n):
    minimum = i

    for j in range(i + 1, n):
        if arr[j] < arr[minimum]:
            minimum = j

    arr[i], arr[minimum] = arr[minimum], arr[i]

print(arr)


# Insertion Sort
arr = [12, 11, 13, 5, 6]

for i in range(1, len(arr)):
    key = arr[i]

    j = i - 1

    while j >= 0 and key < arr[j]:
        arr[j + 1] = arr[j]
        j -= 1

    arr[j + 1] = key

print(arr)


# Recursion factorial
def factorial(n):
    if n == 1:
        return 1
    return n * factorial(n - 1)

print(factorial(5))


# Recursion Fibonacci
def fibonacci(n):
    if n <= 1:
        return n

    return fibonacci(n - 1) + fibonacci(n - 2)


for i in range(10):
    print(fibonacci(i), end=" ")
