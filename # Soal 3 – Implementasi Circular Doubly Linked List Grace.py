# Soal 3 – Implementasi Circular Doubly Linked List
# Buat class CircularDoublyLinkedList dengan ketentuan:

# Node terakhir terhubung kembali ke head
# Head memiliki prev ke tail
# Method:
# append(data)
# prepend(data)
# display() → tampilkan isi (loop 1 kali saja, jangan infinite)

# Jawaban Soal 3 – Circular Doubly Linked List
class Node:
    def __init__(self, data):
        self.data = data
        self.prev = None
        self.next = None

class CircularDoublyLinkedList:
    def __init__(self):
        self.head = None

    def append(self, data):
        new_node = Node(data)

        if not self.head:
            self.head = new_node
            self.head.next = self.head
            self.head.prev = self.head
            return

        tail = self.head.prev

        tail.next = new_node
        new_node.prev = tail
        new_node.next = self.head
        self.head.prev = new_node

    def prepend(self, data):
        self.append(data)
        self.head = self.head.prev

    def display(self):
        if not self.head:
            return
        
        temp = self.head
        while True:
            print(temp.data, end=" <-> ")
            temp = temp.next
            if temp == self.head:
                break
        print("(kembali ke head[1])")


# Testing
cdll = CircularDoublyLinkedList()
cdll.append(1)
cdll.append(2)
cdll.append(3)

cdll.display()


# output/jawaban :
# 1 <-> 2 <-> 3 <-> (kembali ke head[1])