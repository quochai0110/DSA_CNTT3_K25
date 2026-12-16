""" 
HÀNG ĐỢI : QUEUE 
NGUYÊN TẮC :
FIFO (FIRST IN FIRST OUT)      : VÀO TRƯỚC RA TRƯỚC
LILO (LAST IN LAST OUT)        : VÀO SAU RA SAU

CÁC CÀI ĐẶT
    1. DÙNG MẢNG
    2. DÙNG DANH SÁCH LIÊN KẾT
"""

class Queue:
    def __init__(self):
        self.items =  []
    
    # Hàm thêm phần tử vào trong hàng đợi
    def insert_queue(self,value):
        self.items.append(value)
        print(f"thêm phần tử {value} vào trong hàng đợi thành công!")
    # Hàm hiển thị các phần tử trong hàng đợi
    def print(self):
        if len(self.items) == 0:
            print("Danh sách rỗng")
            return
        for index in range(len(self.items)):
            print("item", self.items[index])
    # Đếm số phần tử trong hàng đợi
    def size(self):
        print("số lượng phần tử trong hàng đợi là:", len(self.items))
    # Lấy phần tử trong hàng đợi
    def pop_left(self):
        if not self.items:
            print("Danh sách rỗng")
            return
        print(f"phần tử đầu của hàng đợi là: {self.items.pop(0)}")
queue = Queue()
queue.insert_queue(10)
queue.insert_queue(20)
queue.insert_queue(30)

queue.pop_left()
queue.print()



