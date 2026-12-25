""" 
"SV01" -- > MÃ ASSCI
PHƯƠNG THỨC ORD (ORDINAL )

"""
# print("số sau khi chuyển sang ASSCI",ord("A"))
# def assci(msv):
#     total = 0
#     for char in msv:
#         total = total*31 + ord(char)
#     index = total % 20
#     return index
# print("chuỗi assci:", assci("ABC"))
# print("chuỗi assci:", assci("BCA"))

class TableHash:
    def __init__(self,capacity):
        self.capacity = capacity
        self.table = [None] * capacity
    # hàm  bảng băm  tạo index
    def hash_func(self,msv):
        total = 0
        for char in msv:
            total = total*31 + ord(char)
        index = total % self.capacity
        return index
    # thêm phần tử
    def insert_item(self, msv, ten, lop):
        index = self.hash_func(msv)
        self.table[index] = (msv,ten,lop)
    # hiển thị bảng dữ liệu 
    def print_table (self):
        print("thông tin table: ", self.table)
    # hàm lấy thông tin sinh viên theo mã sinh viên 
    def get_std (self, msv):
        index = self.hash_func(msv)
        student = self.table[index]
        if student is not None:
            print("tên sinh viên là: ",student[1] )
            return
        print("không tìm thấy sinh viên theo mã :", msv)
        
table = TableHash(15)
# print("table", table.table)
table.insert_item("sv01","bích ngọc", "cntt3")
table.insert_item("sv02","thiên đức", "cntt3")
table.insert_item("sv05","nam", "cntt1")
# table.print_table()
table.get_std("sv01")
table.get_std("sv02")
table.get_std("sv05")
""" 
dictionary  {
    "key" : "Value"
}

"""
