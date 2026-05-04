# Question 5 - Intersection

from LinkedList import LinkedList, Node # impor LinkedList dan Node dari modul LinkedList

def intersection(llA, llB): # fungsi untuk menemukan intersection antara dua linked list
    if llA.tail is not llB.tail: # jika tail tidak sama, tidak ada intersection
        return False # kembalikan False bila tidak ada node yang sama
    
    lenA = len(llA) # hitung panjang linked list A
    lenB = len(llB) # hitung panjang linked list B

    shorter = llA if lenA < lenB else llB # pilih list yang lebih pendek
    longer = llB if lenA < lenB else llA # pilih list yang lebih panjang

    diff = len(longer) - len(shorter) # selisih panjang kedua list
    longerNode = longer.head # mulai dari head list yang lebih panjang
    shorterNode = shorter.head # mulai dari head list yang lebih pendek

    for i in range(diff): # geser pointer pada list yang lebih panjang
        longerNode = longerNode.next # majukan satu node
    
    while shorterNode is not longerNode: # ulangi sampai menemukan node yang sama
        shorterNode = shorterNode.next # majukan node pendek
        longerNode = longerNode.next # majukan node panjang
    
    return longerNode # kembalikan node intersection

# Helper addition method
def addSameNode(llA, llB, value): # fungsi helper untuk menambahkan node yang sama ke dua list
    tempNode = Node(value) # buat node baru dengan nilai value
    llA.tail.next = tempNode # hubungkan node baru ke tail list A
    llA.tail = tempNode # perbarui tail list A
    llB.tail.next = tempNode # hubungkan node baru ke tail list B
    llB.tail = tempNode # perbarui tail list B

llA = LinkedList() # buat linked list A
llA.generate(3,0, 10) # generate 3 node dengan nilai acak 0-10

llB = LinkedList() # buat linked list B
llB.generate(4,0, 10) # generate 4 node dengan nilai acak 0-10

addSameNode(llA, llB, 11) # tambahkan node intersection pertama dengan nilai 11
addSameNode(llA, llB, 14) # tambahkan node intersection kedua dengan nilai 14

print(llA) # tampilkan linked list A
print(llB) # tampilkan linked list B

print(intersection(llA, llB)) # tampilkan node intersection yang ditemukan


# Jawaban :

# Fungsi intersection mencari node pertama yang sama (berdasarkan referensi memori) 
# antara dua LinkedList dengan cara menyamakan panjang lalu membandingkan node satu per satu.
# Agar hasilnya menampilkan nilai, gunakan :
# .value) pada belakang print(intersection(llA, llB), 
# karena tanpa itu yang ditampilkan adalah objek node, bukan nilainya.

# output (tanpa .value)) :

# 0 -> 6 -> 2 -> 11 -> 14
# 1 -> 0 -> 0 -> 5 -> 11 -> 14
# <LinkedList.Node object at 0x0000025B758538A0>

# output (dengan .value)) :

# 10 -> 8 -> 8 -> 11 -> 14
# 6 -> 0 -> 3 -> 2 -> 11 -> 14
# 11