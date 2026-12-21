class Node:
    def __init__(self, data):
        self.data = data
        self.next = None
class Queue:
    def __init__(self,capacity):
        self.capacity = capacity
        self.front = None 
        self.rear  = None
        self.size = 0
    # HÀM THÊM PHẦN TỬ VÀO HÀNG ĐỢI
    def enque(self,value):
        # kiểm tra hàng đợi có chỗ trống hay không
        if self.size == self.capacity:
            return "hàng đợi đầy!"
        """ 
            Nhập thông tin xe gồm có biển số, % pin
        """
        priority = 1 #:xe ưu tiên có % pin < 20
        priority = 0 #: xe thường có phần % pin >=20
        if priority == 1:
            high_queue.enque("29A-123.45")
        else:
            normal_queue.enque("29A-123.45")
        self.size += 1
    # Hàm xóa phần tử khởi hàng đợi
    def deque(self):
        if self.front is None:
            return "hàng đợi rỗng!"
        # giá trị phần tử cần xóa
        value = self.front.data
        self.front= self.front.next    
        self.size -= 1
            
#  Tạo 2 hàng đợi có độ ưu tiên : ưu tiên, thường
high_queue = Queue()
normal_queue = Queue()

        