from LinkedList import LinkedList  # Mengimpor class LinkedList dari file LinkedList.py

def nthToLast(ll, n):  # Fungsi untuk mengembalikan node ke-n dari belakang linked list
    pointer1 = ll.head  # Inisialisasi pointer1 di posisi head (akan berjalan lambat)
    pointer2 = ll.head  # Inisialisasi pointer2 di posisi head (akan berjalan cepat/duluan)

    for i in range(n):  # Loop sebanyak n kali untuk menjauhkan pointer2 dari pointer1
        if pointer2 is None:  # Cek apakah pointer2 sudah mencapai akhir sebelum n langkah
            return None  # Kembalikan None jika n lebih besar dari panjang linked list
        pointer2 = pointer2.next  # Pindahkan pointer2 ke node berikutnya

    while pointer2:  # Loop selama pointer2 belum mencapai akhir linked list (None)
        pointer1 = pointer1.next  # Gerakkan pointer1 satu langkah ke depan
        pointer2 = pointer2.next  # Gerakkan pointer2 satu langkah ke depan
    return pointer1  # Kembalikan pointer1 yang kini berada di posisi ke-n dari belakang

customLL = LinkedList()  # Membuat objek LinkedList baru
customLL.generate(10, 0, 99)  # Menghasilkan 10 node dengan nilai random antara 0 sampai 99
print(customLL)  # Mencetak isi linked list
print(nthToLast(customLL, 3))  # Memanggil fungsi nthToLast untuk mengambil node ke-3 dari belakang


# Jawaban :

# Fungsi : nthToLast mengembalikan node ke-n dari belakang.
# Karena yang dikembalikan adalah node, maka untuk melihat nilainya perlu mengakses atribut :
# .value) dari node tersebut saat melakukan print.
# dengan menambahkan : .value) di belakang setelah : print(nthToLast(customLL, 3)

# output tanpa (.value) :

# 51 -> 86 -> 69 -> 69 -> 21 -> 90 -> 60 -> 32 -> 6 -> 82
# <LinkedList.Node object at 0x000001A76F5338A0>

# output dengan (.value) :

# 24 -> 46 -> 21 -> 97 -> 17 -> 3 -> 38 -> 96 -> 51 -> 13
# 96