""" 
NGĂN XẾP : STACK 
LIFO   : VÀO SAU RA TRƯỚC
FILO   : VÀO TRƯỚC RA SAU

2 CÁCH TRIỂN KHAI
    + C1: DÙNG MẢNG
    + C2: DÙNG DANH SÁCH LIÊN KẾT

"""
class Stack:
    def __init__(self):
        self.items = []
    # Thêm phần tử vào trong ngăn xếp
    def insert(self,value):
        self.items.append(value)
        print(f"thêm phần tử có giá trị {value} thành công!")
    # Hiển thị các phần tử trong ngăn xếp từ đỉnh xuống đáy 
    def print (self):
        # kiểm tra xem trong ngăn xếp có phần tử nào hay không
        if len(self.items) == 0:
            print("trong ngăn xếp không có phần tử nào?")
            return
        for index in range(len(self.items)-1,-1,-1):
            print("item", self.items[index])
    # hàm đếm số phần tử trong ngăn xếp
    def size (self):
        print(f"số lượng phần tử trong ngăn xếp là {len(self.items)}")
        
    # hàm lấy phần tử trong ngăn xếp (lấy phần tử từ đỉnh ngăn xếp)
    def pop(self):
        # kiểm tra trong ngăn xếp có phần tử nào hay chưa
        if len(self.items) == 0:
                    print("trong ngăn xếp không có phần tử nào?")
                    return
        print("phần tử đỉnh được lấy ra là", self.items.pop())
    # hàm kiểm tra phần tử đỉnh 
    def peek(self):
        # kiểm tra xem trong ngăn xếp có phần tử nào hay không
        if len(self.items) == 0:
            print("không có phần tử nào trong ngăn xếp!")
            return
        print("phần tử đỉnh của ngăn xếp là: ", self.items[-1])
arr = [4,7,9,11,5]        
print(11111, arr[-1])   
stack = Stack()
stack.insert(10)
stack.insert(20)
stack.insert(30)
# stack.print()
# stack.size()
stack.pop()
stack.peek()
# stack.print()