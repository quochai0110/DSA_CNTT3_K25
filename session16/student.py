class TableStd:
    def __init__(self, capacity):
        self.capacity = capacity
        # self.table = [None] * capacity
        self.table = [ [] for _ in range(capacity)]
    def hash_function(self, ten_sv):
        total = 0
        for ki_tu in ten_sv:
            total += total*27 + ord(ki_tu)
        index = total % self.capacity
        return index
    def push_sdt(self, msv, ten_sv, lop):
        index = self.hash_function(ten_sv)
        student = {
            "msv": msv,
            "name":ten_sv,
            "class": lop
        }
        self.table[index]= student
    #  hiển thị
    def print_table(self):
        print("thông tin bảng:", self.table)
    #  tìm kiếm sinh viên
    def get_student_by_name(self, student_name):
        index = self.hash_function(student_name)
        student = self.table[index]
        if not student:
            print("không tìm thấy sinh viên có tên là:", student_name)
            return
        print(f"thông tin sinh viên có tên là {student_name} ",student)
        
table_std = TableStd(20)
print(111111,table_std.table)
# THÊM SINH VIÊN
table_std.push_sdt("ngochb","hà bích ngọc","cntt1")
table_std.push_sdt("datlt","lương trọng đạt","cntt2")
table_std.push_sdt("khanhvq","vũ quốc khánh","cntt3")
# table_std.print_table()
#  tìm sinh viên theo tên
# table_std.get_student_by_name("chu đình minh")