# Soal 2 – Operasi Lanjutan Doubly Linked List
# Kembangkan dari soal 1 dengan menambahkan:

# insert_at_position(pos, data)
# delete(data) → hapus node berdasarkan nilai
# search(data) → mengembalikan posisi node
# Contoh Kasus:
# Input:
# append(10), append(20), append(30)
# insert_at_position(2, 15)
# delete(20)

# Jawaban Soal 2 – Operasi Lanjutan

class Node:
    def __init__(self, data):
        self.data = data
        self.prev = None
        self.next = None

class DoublyLinkedList:
    def __init__(self):
        self.head = None

    def append(self, data):
        new_node =  Node(data)
        if not self.head:
            self.head = new_node
            return
        
        temp = self.head
        while temp.next:
            temp = temp.next
        
        temp.next = new_node
        new_node.prev = temp

    def insert_at_position(self, pos, data):
        new_node = Node(data)

        if pos == 1:
            new_node.next = self.head
            if self.head:
                self.head.prev = new_node
            self.head = new_node
            return

        temp = self.head
        for _ in range(pos - 2):
            if not temp:
                return
            temp = temp.next

        new_node.next = temp.next
        if temp.next:
            temp.next.prev = new_node
        temp.next = new_node
        new_node.prev = temp

    def delete(self, data):
        temp = self.head

        while temp:
            if temp.data == data:
                if temp.prev:
                    temp.prev.next = temp.next
                else:
                    self.head = temp.next
                
                if temp.next:
                    temp.next.prev = temp.prev
                return
            temp = temp.next

    def search(self, data):
        temp = self.head
        pos = 1
        while temp:
            if temp.data == data:
                return pos
            temp = temp.next
            pos += 1
        return -1

    def display(self):
        temp = self.head
        while temp:
            print(temp.data, end=" <-> ")
            temp = temp.next
        print("None")


# Testing
dll = DoublyLinkedList()
dll.append(10)
dll.append(20)
dll.append(30)

dll.insert_at_position(2, 15)
dll.delete(20)

dll.display()
print("Posisi 30:", dll.search(30))


# output/jawaban :

# 10 <-> 15 <-> 30 <-> None
# Posisi 30: 3