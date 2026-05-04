# Unsorted LinkedList

class Node:
    def __init__(self, value=None):
        self.value = value
        self.next = None

class LinkedList:
    def __init__(self):
        self.head = None
        self.tail = None

    def __str__(self):
        values = []
        current = self.head
        while current:
            values.append(str(current.value))
            current = current.next
        return " -> ".join(values)
    
    def __len__(self):
        count = 0
        current = self.head
        while current:
            count += 1
            current = current.next
        return count

    def append(self, value):
        newNode = Node(value)
        if self.head is None:
            self.head = newNode
            self.tail = newNode
            return
        
        self.tail.next = newNode
        self.tail = newNode

    def generate(self, n, min_val, max_val):
        import random
        self.head = Node(random.randint(min_val, max_val))
        current = self.head
        for _ in range(n - 1):
            newNode = Node(random.randint(min_val, max_val))
            current.next = newNode
            current = newNode

        self.tail = current