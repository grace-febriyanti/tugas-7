# Soal 1 – Implementasi Dasar Doubly Linked List
# Buatlah class DoublyLinkedList dengan fitur berikut:

# Node memiliki atribut: data, prev, next
# Method:
# append(data) → menambah node di akhir
# prepend(data) → menambah node di awal
# display_forward() → menampilkan isi dari depan ke belakang
# display_backward() → menampilkan isi dari belakang ke depan


# Jawaban Soal 1 - Doubly Linked List Dasar
class Node:
    def __init__(self, data):
        self.data = data
        self.prev = None
        self.next = None

class DoublyLinkedList:
    def __init__(self):
        self.head = None

    def append(self, data):
        new_node = Node(data)
        if not self.head:
            self.head = new_node
            return
        
        temp = self.head
        while temp.next:
            temp = temp.next
        
        temp.next = new_node
        new_node.prev = temp

    def prepend(self, data):
        new_node = Node(data)
        if self.head:
            self.head.prev = new_node
            new_node.next = self.head
        self.head = new_node

    def display_forward(self):
        temp = self.head
        while temp:
            print(temp.data, end=" <-> ")
            temp = temp.next
        print("None")

    def display_backward(self):
        temp = self.head
        if not temp:
            return
        
        while temp.next:
            temp = temp.next
        
        while temp:
            print(temp.data, end=" <-> ")
            temp = temp.prev
        print("None")


# Testing
dll = DoublyLinkedList()
dll.append(10)
dll.append(20)
dll.append(30)

dll.display_forward()
dll.display_backward()

# output/Jawaban :

# 10 <-> 20 <-> 30 <-> None
# 30 <-> 20 <-> 10 <-> None