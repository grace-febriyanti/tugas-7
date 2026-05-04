# Question 1 - Remove Dups : Write a code to remove duplicates from an unsorted linked list.

from LinkedList import LinkedList  # Mengimpor class LinkedList dari file LinkedList.py

def removeDups(ll):  # Fungsi untuk menghapus duplikat menggunakan set (bantuan memori ekstra)
    if ll.head is None:  # Mengecek apakah linked list kosong (head None)
        return  # Mengembalikan None jika linked list kosong, tidak ada yang dihapus
    else:  # Jika linked list tidak kosong, lakukan penghapusan duplikat
        currentNode = ll.head  # Menyimpan node awal (head) sebagai node saat ini
        visited = set([currentNode.value])  # Membuat set untuk menyimpan nilai yang sudah dikunjungi, isi awal nilai head
        while currentNode.next:  # Loop selama node saat ini masih memiliki node berikutnya
            if currentNode.next.value in visited:  # Cek apakah nilai node berikutnya sudah ada di set visited
                currentNode.next = currentNode.next.next  # Lewati node duplikat dengan mengubah pointer next
            else:  # Jika nilai node berikutnya belum pernah dikunjungi
                visited.add(currentNode.next.value)  # Tambahkan nilai node berikutnya ke set visited
                currentNode = currentNode.next  # Pindah ke node berikutnya untuk pengecekan selanjutnya
        return ll  # Mengembalikan linked list yang sudah dihapus duplikatnya

def removeDups1(ll):  # Fungsi untuk menghapus duplikat tanpa memori tambahan (nested loop / runner technique)
    if ll.head is None:  # Mengecek apakah linked list kosong (head None)
        return  # Mengembalikan None jika linked list kosong, tidak ada yang dihapus
    
    currentNode = ll.head  # Menyimpan node awal (head) sebagai node saat ini (outer loop)
    while currentNode:  # Loop selama currentNode masih ada (tidak None)
        runner = currentNode  # Membuat pointer runner yang mulai dari posisi currentNode
        while runner.next:  # Inner loop: selama runner masih memiliki node berikutnya
            if runner.next.value == currentNode.value:  # Cek apakah nilai node berikutnya runner sama dengan currentNode
                runner.next = runner.next.next  # Lewati node duplikat dengan mengubah pointer next runner
            else:  # Jika nilai node berikutnya runner tidak sama dengan currentNode
                runner = runner.next  # Pindah runner ke node berikutnya untuk pengecekan lanjutan
        currentNode = currentNode.next  # Pindah currentNode ke node berikutnya setelah inner loop selesai
    return ll.head  # Mengembalikan head dari linked list yang sudah dihapus duplikatnya

customLL = LinkedList()  # Membuat objek LinkedList baru
customLL.generate(10, 0, 99)  # Menghasilkan 10 node dengan nilai random antara 0 sampai 99
print(customLL)  # Mencetak linked list sebelum penghapusan duplikat
removeDups1(customLL)  # Memanggil fungsi removeDups1 untuk menghapus duplikat pada linked list
print(customLL)  # Mencetak linked list setelah penghapusan duplikat


# jawaban :

# Program ini menghapus duplikasi pada linked list unsorted.
# Karena data di-generate secara random, kemungkinan terdapat atau tidak terdapat duplikasi.
# Jika ada duplikasi, maka node yang sama akan dihapus.
# Jika tidak ada, maka output tetap sama karena tidak ada perubahan yang dilakukan.

# output random dengan duplikat (duplikat akan dihapus):

# 16 -> 67 -> 2 -> 49 -> 87 -> 36 -> 56 -> 33 -> 60 -> 2
# 16 -> 67 -> 2 -> 49 -> 87 -> 36 -> 56 -> 33 -> 60

# output random tanpa duplikat (tidak terhapus karena tidak ada duplikat):

# 23 -> 31 -> 29 -> 89 -> 74 -> 79 -> 25 -> 98 -> 99 -> 13
# 23 -> 31 -> 29 -> 89 -> 74 -> 79 -> 25 -> 98 -> 99 -> 13
