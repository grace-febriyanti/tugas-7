# Question 4 - Sum Lists

from LinkedList import LinkedList # impor kelas LinkedList dari modul LinkedList

def sumList(llA, llB): # fungsi untuk menjumlahkan dua linked list digit per digit
    n1 = llA.head # atur penunjuk n1 ke head linked list pertama
    n2 = llB.head # atur penunjuk n2 ke head linked list kedua
    carry = 0 # inisialisasi nilai carry awal
    ll = LinkedList() # buat linked list baru untuk menyimpan hasil

    while n1 or n2: # ulangi selama masih ada node di salah satu list
        result = carry # mulai dengan carry dari penjumlahan sebelumnya
        if n1: # jika masih ada node di list pertama
            result += n1.value # tambahkan nilai node pertama ke result
            n1 = n1.next # geser penunjuk n1 ke node selanjutnya
        if n2: # jika masih ada node di list kedua
            result += n2.value # tambahkan nilai node kedua ke result
            n2 = n2.next # geser penunjuk n2 ke node selanjutnya
        ll.append(int(result % 10)) # simpan digit satuan hasil ke list baru
        carry = result / 10 # hitung carry berikutnya dari hasil pembagian 10
    
    return ll # kembalikan linked list hasil penjumlahan

llA = LinkedList() # buat linked list A untuk angka pertama
llA.append(7) # tambahkan digit 7 ke list A
llA.append(1) # tambahkan digit 1 ke list A
llA.append(6) # tambahkan digit 6 ke list A

llB = LinkedList() # buat linked list B untuk angka kedua
llB.append(5) # tambahkan digit 5 ke list B
llB.append(9) # tambahkan digit 9 ke list B
llB.append(2) # tambahkan digit 2 ke list B
print(llA) # tampilkan list A
print(llB) # tampilkan list B
print(sumList(llA, llB)) # tampilkan hasil penjumlahan kedua list


# Jawaban :

# Program menjumlahkan dua linked list digit per digit dengan membawa carry,
# sehingga menghasilkan linked list baru yang merepresentasikan hasil penjumlahan.
# Hasil penjumlahan ditampilkan dalam bentuk linked list (angka terbalik), bukan angka biasa

# output :
# 7 -> 1 -> 6
# 5 -> 9 -> 2
# 2 -> 1 -> 9 # hasil penjumlahan (terbalik)