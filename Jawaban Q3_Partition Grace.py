# Question 3 - Write code to partition a linked list around a value x, 
#              such that all nodes less than x come before all nodes greater than or equal to x. 

from LinkedList import LinkedList # impor kelas LinkedList dari file LinkedList

def partition(ll, x): # fungsi untuk mempartisi linked list berdasarkan nilai x
    curNode = ll.head # atur node saat ini ke head dari linked list
    ll.tail = ll.head # inisialisasi tail agar mulai dari head

    while curNode: # ulangi selama masih ada node saat ini
        nextNode = curNode.next # simpan referensi node berikutnya sebelum memodifikasi
        curNode.next = None # lepaskan link next dari node saat ini
        if curNode.value < x: # jika nilai node kurang dari x
            curNode.next = ll.head # sisipkan node ini di depan list
            ll.head = curNode # perbarui head menjadi node saat ini
        else: # jika nilai node lebih besar atau sama dengan x
            ll.tail.next = curNode # tambahkan node ini di belakang tail
            ll.tail = curNode # perbarui tail menjadi node saat ini
        curNode = nextNode # pindah ke node berikutnya dari list asli
    
    if ll.tail.next is not None: # jika tail masih menunjuk ke node lama
        ll.tail.next = None # akhiri list agar tidak ada referensi tersisa

customLL = LinkedList() # buat instance LinkedList baru untuk contoh
customLL.generate(10,0,99) # hasilkan 10 node dengan nilai acak antara 0 dan 99
print(customLL) # tampilkan daftar awal sebelum dipartisi
partition(customLL, 30) # panggil fungsi partition dengan x = 30
print(customLL) # tampilkan daftar setelah dipartisi


# jawaban :

# Linked list dipartisi berdasarkan nilai x(30),
# di mana semua node dengan nilai kurang dari x dipindahkan ke bagian depan,
# dan node dengan nilai lebih besar atau sama dengan x ditempatkan di belakang.
# Proses ini dilakukan secara in-place dengan mengubah pointer antar node.

# output :

# 11 -> 41 -> 53 -> 36 -> 46 -> 23 -> 23 -> 98 -> 99 -> 47
# 23 -> 23 -> 11 -> 41 -> 53 -> 36 -> 46 -> 98 -> 99 -> 47