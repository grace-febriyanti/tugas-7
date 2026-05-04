class Node:  # Membuat class Node untuk merepresentasikan setiap node
    def __init__(self, value=None):  # Constructor untuk inisialisasi objek Node
        self.value = value  # Menyimpan nilai/data pada node
        self.next = None  # Pointer ke node berikutnya, default None
        self.prev = None  # Pointer ke node sebelumnya, default None

class DoublyLinkedList:  # Membuat class DoublyLinkedList untuk mengelola DLL
    def __init__(self):  # Constructor untuk inisialisasi objek DoublyLinkedList
        self.head = None  # Inisialisasi head sebagai None (list kosong)
        self.tail = None  # Inisialisasi tail sebagai None (list kosong)

    def __iter__(self):  # Method iterator agar DLL dapat di-iterasi
        node = self.head  # Memulai iterasi dari node head
        while node:  # Loop selama node masih ada
            yield node  # Mengembalikan node saat ini
            node = node.next  # Pindah ke node berikutnya

    def createDLL(self, nodeValue):  # Method untuk membuat DLL dengan satu node
        node = Node(nodeValue)  # Membuat objek Node baru
        node.prev = None  # Node pertama tidak memiliki node sebelumnya
        node.next = None  # Node pertama tidak memiliki node berikutnya
        self.head = node  # Mengatur head menunjuk ke node baru
        self.tail = node  # Mengatur tail menunjuk ke node baru
        return "The DLL is created Successfully"  # Mengembalikan pesan sukses

    def insertNode(self, nodeValue, location):  # Method untuk menyisipkan node baru
        if self.head is None:  # Mengecek apakah DLL masih kosong
            print("The node cannot be inserted")  # Cetak pesan jika DLL kosong
        else:  # Jika DLL tidak kosong, lakukan penyisipan
            newNode = Node(nodeValue)  # Membuat node baru dengan nilai yang diberikan
            if location == 0:  # Jika location 0, sisipkan di awal
                newNode.prev = None  # Node baru tidak memiliki node sebelumnya
                newNode.next = self.head  # Next node baru menunjuk ke head lama
                self.head.prev = newNode  # Prev head lama menunjuk ke node baru
                self.head = newNode  # Update head menjadi node baru
            elif location == 1:  # Jika location 1, sisipkan di akhir
                newNode.next = None  # Node baru tidak memiliki node berikutnya
                newNode.prev = self.tail  # Prev node baru menunjuk ke tail lama
                self.tail.next = newNode  # Next tail lama menunjuk ke node baru
                self.tail = newNode  # Update tail menjadi node baru
            else:  # Jika location selain 0 dan 1, sisipkan di posisi tengah
                tempNode = self.head  # Mulai pencarian dari head
                index = 0  # Inisialisasi indeks mulai dari 0
                while index < location - 1:  # Loop mencari posisi sebelum target
                    tempNode = tempNode.next  # Pindah ke node berikutnya
                    index += 1  # Increment indeks
                newNode.next = tempNode.next  # Next node baru ke node setelah tempNode
                newNode.prev = tempNode  # Prev node baru ke tempNode
                newNode.next.prev = newNode  # Update prev node setelahnya ke node baru
                tempNode.next = newNode  # Update next tempNode ke node baru

    def traverseDLL(self):  # Method traversal maju dari head ke tail
        if self.head is None:  # Mengecek apakah DLL kosong
            print("There is not any element to traverse")  # Cetak pesan jika kosong
        else:  # Jika DLL tidak kosong, lakukan traversal
            tempNode = self.head  # Mulai traversal dari head
            while tempNode:  # Loop selama node masih ada
                print(tempNode.value)  # Cetak nilai node saat ini
                tempNode = tempNode.next  # Pindah ke node berikutnya

    def reverseTraversalDLL(self):  # Method traversal mundur dari tail ke head
        if self.head is None:  # Mengecek apakah DLL kosong
            print("There is not any element to traverse")  # Cetak pesan jika kosong
        else:  # Jika DLL tidak kosong, lakukan traversal mundur
            tempNode = self.tail  # Mulai traversal dari tail
            while tempNode:  # Loop selama node masih ada
                print(tempNode.value)  # Cetak nilai node saat ini
                tempNode = tempNode.prev  # Pindah ke node sebelumnya

    def searchDLL(self, nodeValue):  # Method untuk mencari nilai dalam DLL
        if self.head is None:  # Mengecek apakah DLL kosong
            return "There is not any element in the list"  # Kembalikan pesan jika kosong
        else:  # Jika DLL tidak kosong, lakukan pencarian
            tempNode = self.head  # Mulai pencarian dari head
            while tempNode:  # Loop selama node masih ada
                if tempNode.value == nodeValue:  # Cek apakah nilai node sama dengan target
                    return tempNode.value  # Kembalikan nilai jika ditemukan
                tempNode = tempNode.next  # Pindah ke node berikutnya
            return "The node does not exist in this list"  # Kembalikan pesan jika tidak ditemukan

    def deleteNode(self, location):  # Method untuk menghapus node berdasarkan lokasi
        if self.head is None:  # Mengecek apakah DLL kosong
            print("There is not any element in DLL")  # Cetak pesan jika kosong
        else:  # Jika DLL tidak kosong, lakukan penghapusan
            if location == 0:  # Jika location 0, hapus node di awal
                if self.head == self.tail:  # Jika hanya ada satu node
                    self.head = None  # Hapus head (jadi None)
                    self.tail = None  # Hapus tail (jadi None)
                else:  # Jika lebih dari satu node
                    self.head = self.head.next  # Pindahkan head ke node berikutnya
                    self.head.prev = None  # Hapus referensi prev dari head baru
            elif location == 1:  # Jika location 1, hapus node di akhir
                if self.head == self.tail:  # Jika hanya ada satu node
                    self.head = None  # Hapus head (jadi None)
                    self.tail = None  # Hapus tail (jadi None)
                else:  # Jika lebih dari satu node
                    self.tail = self.tail.prev  # Pindahkan tail ke node sebelumnya
                    self.tail.next = None  # Hapus referensi next dari tail baru
            else:  # Jika location selain 0 dan 1, hapus node di tengah
                curNode = self.head  # Mulai pencarian dari head
                index = 0  # Inisialisasi indeks mulai dari 0
                while index < location - 1:  # Loop mencari node sebelum target
                    curNode = curNode.next  # Pindah ke node berikutnya
                    index += 1  # Increment indeks
                curNode.next = curNode.next.next  # Lewati node yang akan dihapus
                curNode.next.prev = curNode  # Update prev node setelahnya ke curNode
            print("The node has been successfully deleted")  # Cetak pesan sukses hapus

    def deleteDLL(self):  # Method untuk menghapus seluruh node dalam DLL
        if self.head is None:  # Mengecek apakah DLL kosong
            print("There is not any node in DLL")  # Cetak pesan jika kosong
        else:  # Jika DLL tidak kosong, hapus semua node
            tempNode = self.head  # Mulai dari head
            while tempNode:  # Loop selama node masih ada
                tempNode.prev = None  # Hapus referensi prev dari node saat ini
                tempNode = tempNode.next  # Pindah ke node berikutnya
            self.head = None  # Set head menjadi None (list kosong)
            self.tail = None  # Set tail menjadi None (list kosong)
            print("The DLL has been successfully deleted")  # Cetak pesan sukses hapus

doubyLL = DoublyLinkedList()  # Membuat objek DoublyLinkedList baru
doubyLL.createDLL(5)  # Membuat DLL dengan node pertama bernilai 5
doubyLL.insertNode(0, 0)  # Menyisipkan node nilai 0 di awal (location 0)
doubyLL.insertNode(2, 1)  # Menyisipkan node nilai 2 di akhir (location 1)
doubyLL.insertNode(6, 2)  # Menyisipkan node nilai 2 di posisi indeks 2 (tengah)
print([node.value for node in doubyLL])  # Cetak list nilai menggunakan iterator
doubyLL.deleteDLL()  # Menghapus seluruh DLL
print([node.value for node in doubyLL])  # Cetak list nilai setelah dihapus (kosong)


# output :

# [0, 5, 6, 2]
# The DLL has been successfully deleted
# []