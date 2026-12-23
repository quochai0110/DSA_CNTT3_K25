""" 
SV01: ĐƯA VÀO VỊ TRÍ SỐ 1
SV02: ĐƯA VÀO VỊ TRÍ SỐ 2
...
SV12: ĐƯA VÀO VỊ TRÍ SỐ 12

"""
# text = "SV01"
# print(11111, int(text[2:]))
# Cấp phát ô nhớ cho 12 phần tử
students = [None] * 12
def hash_table(msv, value):
    index = int(msv[2:])
    print("index", index)
    students[index] = value
    
hash_table("SV11","Ngọc")
hash_table("SV05","Long")
print("danh sách sinh viên ", students)
""" 
đi tìm kiếm
1 bạn só mã sinh viên là : SV11
"""
def search(msv):
    index = int(msv[2:])
    print("thông tin sinh viên cần tìm là:", students[index])
search("SV11")
""" 
GIỜ THẦY TRUYỀN VÀO SV15, 16, 17 THÌ LƯU THẾ NÀO?
INDEX = VỊ TRÍ MOD CAPACITY
SV15: THÌ LƯU Ở Ô SỐ : 3
SV07: LƯU Ở Ô   SỐ   : 7 : ĐẠT 
SV19: LƯU Ở Ô SỐ     : 7 : ĐẠT -- > QUỲNH --> NONE
VA CHẠM (COLLISION)
GIẢI PHÁP : 
    1: NẾU Ô ĐÃ CÓ GIÁ TRỊ THÌ SẼ CHUYỂN SANG Ô KHÁC ĐỂ LƯU : (KĨ THUẬT OPEN ADDRESSING)
    2: DANH SÁCH LIÊN KẾT ĐỂ LƯU ( kĩ thuật SEPERATE)
"""
class Node:
    def __init__(self, value):
        self.value = value
        self.next  = None
class LinkedList:
    def __init__(self):
        self.head = None
        self.size = 0
class Hash_Table:
    def __init__(self, capacity):
        self.capacity = capacity
        self.data = [None] * capacity
    def hash_table_key(self,key, value):
        index = int(key[2:]) % (self.capacity)
        return index
    def insert_value(self, value):
        new_node = Node(value)
        ll = LinkedList()
        if ll.head is None:
            ll.head = new_node
        else:
            new_node.next = ll.head
            ll.head = new_node
        ll.size += 1
    # tìm kiếm phần tử :
    
        
        
        
