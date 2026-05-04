class Node:  # Membuat class Node untuk merepresentasikan setiap node dalam linked list
    def __init__(self, value=None):  # Constructor/method untuk inisialisasi objek Node dengan nilai awal
        self.value = value  # Menyimpan nilai/data pada node, default None jika tidak diberikan
        self.next = None  # Pointer untuk menunjuk ke node berikutnya (next), default None
        self.prev = None  # Pointer untuk menunjuk ke node sebelumnya (previous), default None

class CircularDoublyLinkedList:  # Membuat class CircularDoublyLinkedList untuk mengelola struktur data CDLL
    def __init__(self):  # Constructor/method untuk inisialisasi objek CircularDoublyLinkedList
        self.head = None  # Inisialisasi pointer head (kepala) sebagai None, menandakan list masih kosong
        self.tail = None  # Inisialisasi pointer tail (ekor) sebagai None, menandakan list masih kosong

    def __iter__(self):  # Method iterator untuk membuat objek CDLL dapat di-iterasi (misalnya dalam for loop)
        node = self.head  # Memulai iterasi dari node pertama (head)
        while node:  # Loop selama node masih ada (tidak None)
            yield node  # Mengembalikan/menyalurkan node saat ini ke pemanggil iterasi
            node = node.next  # Pindah ke node berikutnya setelah node saat ini
            if node == self.tail.next:  # Kondisi berhenti: jika sudah kembali ke node setelah tail (sudah satu putaran penuh)
                break  # Keluar dari loop agar tidak iterasi terus-menerus (infinite loop)

    def createCDLL(self, nodeValue):  # Method untuk membuat Circular Doubly Linked List baru dengan satu node
        newNode = Node(nodeValue)  # Membuat objek Node baru dengan nilai yang diberikan
        self.head = newNode  # Mengatur head menunjuk ke node baru (node pertama)
        self.tail = newNode  # Mengatur tail menunjuk ke node baru (sekaligus node terakhir)
        newNode.prev = newNode  # Karena hanya satu node, prev menunjuk ke dirinya sendiri (sirkular)
        newNode.next = newNode  # Karena hanya satu node, next menunjuk ke dirinya sendiri (sirkular)
        return "The CDLL is created successfully"  # Mengembalikan pesan sukses bahwa CDLL berhasil dibuat

    def insertCDLL(self, value, location):  # Method untuk menyisipkan/menambahkan node baru ke dalam CDLL
        if self.head is None:  # Mengecek apakah CDLL masih kosong (head None)
            return "The CDLL does not exist"  # Mengembalikan pesan bahwa CDLL belum ada/tidak dapat disisipi
        else:  # Jika CDLL tidak kosong, lakukan penyisipan node
            newNode = Node(value)  # Jika CDLL sudah ada, buat node baru dengan nilai yang diberikan
            if location == 0:  # Jika location 0, artinya sisipkan di awal (sebelum head)
                newNode.next = self.head  # Mengatur next node baru menunjuk ke node head (node pertama saat ini)
                newNode.prev = self.tail  # Mengatur prev node baru menunjuk ke tail (karena sirkular)
                self.head.prev = newNode  # Mengatur prev node head saat ini menunjuk ke node baru
                self.head = newNode  # Mengupdate head agar menunjuk ke node baru (node baru jadi node pertama)
                self.tail.next = newNode  # Mengatur next dari tail menunjuk ke head baru (mempertahankan sirkularitas)
            elif location == 1:  # Jika location 1, artinya sisipkan di akhir (setelah tail)
                newNode.next = self.head  # Mengatur next node baru menunjuk ke head (karena sirkular)
                newNode.prev = self.tail  # Mengatur prev node baru menunjuk ke tail saat ini
                self.head.prev = newNode  # Mengatur prev dari head menunjuk ke node baru
                self.tail.next = newNode  # Mengatur next dari tail saat ini menunjuk ke node baru
                self.tail = newNode  # Mengupdate tail agar menunjuk ke node baru (node baru jadi node terakhir)
            else:  # Jika location selain 0 dan 1, sisipkan di posisi tengah berdasarkan indeks
                tempNode = self.head  # Memulai pencarian dari head untuk menemukan posisi sisip
                index = 0  # Inisialisasi indeks mulai dari 0
                while index < location - 1:  # Loop untuk mencari node sebelum posisi target (location - 1)
                    tempNode = tempNode.next  # Pindah ke node berikutnya
                    index += 1  # Increment indeks
                newNode.next = tempNode.next  # Mengatur next node baru menunjuk ke node setelah tempNode
                newNode.prev = tempNode  # Mengatur prev node baru menunjuk ke tempNode
                newNode.next.prev = newNode  # Mengatur prev dari node yang sebelumnya ada di belakang tempNode agar menunjuk ke node baru
                tempNode.next = newNode  # Mengatur next dari tempNode menunjuk ke node baru
            return "The node has been successfully inserted"  # Mengembalikan pesan sukses bahwa node berhasil disisipkan

    def traversalCDLL(self):  # Method untuk traversal/menelusuri CDLL dari head ke tail (maju)
        if self.head is None:  # Mengecek apakah CDLL kosong
            print("There is not any node for traversal")  # Cetak pesan bahwa tidak ada node untuk ditelusuri
        else:  # Jika CDLL tidak kosong, lakukan traversal maju
            tempNode = self.head  # Memulai traversal dari node head
            while tempNode:  # Loop selama node masih ada
                print(tempNode.value)  # Cetak nilai dari node saat ini
                if tempNode == self.tail:  # Jika node saat ini adalah tail, berhenti (sudah mencapai akhir)
                    break  # Keluar dari loop
                tempNode = tempNode.next  # Pindah ke node berikutnya

    def reverseTraversalCDLL(self):  # Method untuk traversal terbalik/menelusuri CDLL dari tail ke head (mundur)
        if self.head is None:  # Mengecek apakah CDLL kosong
            print("There is not any node for reverse traversal")  # Cetak pesan bahwa tidak ada node untuk ditelusuri mundur
        else:  # Jika CDLL tidak kosong, lakukan traversal mundur
            tempNode = self.tail  # Memulai traversal dari node tail
            while tempNode:  # Loop selama node masih ada
                print(tempNode.value)  # Cetak nilai dari node saat ini
                if tempNode == self.head:  # Jika node saat ini adalah head, berhenti (sudah mencapai awal)
                    break  # Keluar dari loop
                tempNode = tempNode.prev  # Pindah ke node sebelumnya

    def searchCDLL(self, nodeValue):  # Method untuk mencari nilai tertentu dalam CDLL
        if self.head is None:  # Mengecek apakah CDLL kosong
            return "There is not any node in CDLL"  # Mengembalikan pesan bahwa tidak ada node dalam CDLL
        else:  # Jika CDLL tidak kosong, lakukan pencarian nilai
            tempNode = self.head  # Memulai pencarian dari node head
            while tempNode:  # Loop untuk menelusuri setiap node
                if tempNode.value == nodeValue:  # Mengecek apakah nilai node saat ini sama dengan nilai yang dicari
                    return tempNode.value  # Jika sama, kembalikan nilai tersebut (ditemukan)
                if tempNode == self.tail:  # Jika node saat ini adalah tail dan belum ditemukan, nilai tidak ada
                    return "The value does not exist in CDLL"  # Mengembalikan pesan bahwa nilai tidak ditemukan dalam CDLL
                tempNode = tempNode.next  # Pindah ke node berikutnya untuk pencarian selanjutnya

    def deleteNode(self, location):  # Method untuk menghapus node dari CDLL berdasarkan lokasi
        if self.head is None:  # Mengecek apakah CDLL kosong
            print("There is not any node to delete")  # Cetak pesan bahwa tidak ada node yang bisa dihapus
        else:  # Jika CDLL tidak kosong, lakukan penghapusan node
            if location == 0:  # Jika location 0, hapus node di awal (head)
                if self.head == self.tail:  # Jika hanya ada satu node (head sama dengan tail)
                    self.head.prev = None  # Menghapus referensi prev node head
                    self.head.next = None  # Menghapus referensi next node head
                    self.head = None  # Mengatur head menjadi None (list kosong)
                    self.tail = None  # Mengatur tail menjadi None (list kosong)
                else:  # Jika lebih dari satu node
                    self.head = self.head.next  # Pindahkan head ke node berikutnya
                    self.head.prev = self.tail  # Mengatur prev dari head baru menunjuk ke tail (sirkular)
                    self.tail.next = self.head  # Mengatur next dari tail menunjuk ke head baru (sirkular)
            elif location == 1:  # Jika location 1, hapus node di akhir (tail)
                if self.head == self.tail:  # Jika hanya ada satu node (head sama dengan tail)
                    self.head.prev = None  # Menghapus referensi prev node head
                    self.head.next = None  # Menghapus referensi next node head
                    self.head = None  # Mengatur head menjadi None (list kosong)
                    self.tail = None  # Mengatur tail menjadi None (list kosong)
                else:  # Jika lebih dari satu node
                    self.tail = self.tail.prev  # Pindahkan tail ke node sebelumnya
                    self.tail.next = self.head  # Mengatur next dari tail baru menunjuk ke head (sirkular)
                    self.head.prev = self.tail  # Mengatur prev dari head menunjuk ke tail baru (sirkular)
            else:  # Jika location selain 0 dan 1, hapus node di posisi tengah
                curNode = self.head  # Memulai pencarian dari head
                index = 0  # Inisialisasi indeks mulai dari 0
                while index < location - 1:  # Loop untuk mencari node sebelum node yang akan dihapus
                    curNode = curNode.next  # Pindah ke node berikutnya
                    index += 1  # Increment indeks
                curNode.next = curNode.next.next  # Mengatur next dari curNode untuk melewati node berikutnya (menghapus node di tengah)
                curNode.next.prev = curNode  # Mengatur prev dari node setelah node yang dihapus agar menunjuk ke curNode
            print("The node has been successfully deleted")  # Cetak pesan sukses bahwa node telah dihapus

    def deleteCDLL(self):  # Method untuk menghapus seluruh node dalam CDLL
        if self.head is None:  # Mengecek apakah CDLL kosong
            print("There is not any element to delete")  # Cetak pesan bahwa tidak ada elemen yang bisa dihapus
        else:  # Jika CDLL tidak kosong, hapus seluruh node
            self.tail.next = None  # Memutus sambungan sirkular dengan mengatur next dari tail menjadi None
            tempNode = self.head  # Memulai dari head untuk menghapus referensi prev satu per satu
            while tempNode:  # Loop selama node masih ada
                tempNode.prev = None  # Menghapus referensi prev dari node saat ini
                tempNode = tempNode.next  # Pindah ke node berikutnya
            self.head = None  # Mengatur head menjadi None (list kosong)
            self.tail = None  # Mengatur tail menjadi None (list kosong)
            print("The CDLL has been successfully deleted")  # Cetak pesan sukses bahwa CDLL telah dihapus

circularDLL = CircularDoublyLinkedList()  # Membuat objek CircularDoublyLinkedList baru
circularDLL.createCDLL(5)  # Membuat CDLL dengan node pertama bernilai 5
circularDLL.insertCDLL(0, 0)  # Menyisipkan node dengan nilai 0 di awal (location 0)
circularDLL.insertCDLL(1, 1)  # Menyisipkan node dengan nilai 1 di akhir (location 1)
circularDLL.insertCDLL(2, 2)  # Menyisipkan node dengan nilai 2 di posisi indeks 2 (tengah)
print([node.value for node in circularDLL])  # Mencetak list nilai dari CDLL menggunakan list comprehension dan iterator
circularDLL.deleteCDLL()  # Menghapus seluruh CDLL
print([node.value for node in circularDLL])  # Mencetak list nilai dari CDLL setelah dihapus (seharusnya kosong)

# output :

# [0, 5, 2, 1]
# The CDLL has been successfully deleted
# []