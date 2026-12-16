""" 
TRIỂN KHAI :
B1: TẠO NODE
B2: TẠO LIÊN KẾT

"""
class Node:
    def __init__(self, value):
        self.value = value
        self.next = None
        self.pre  = None
node_1 = Node(10)
node_2 = Node(20)
node_3 = Node(30)
node_1.next = node_2
node_2.next = node_3
node_2.pre  = node_1
node_3.pre  = node_2

class DoublyLinkedList:
    def __init__(self):
        self.head = node_1
        self.tail = node_3
doubly_ll = DoublyLinkedList()
#  HIỂN THỊ DANH SÁCH CÁC NODE
def print_node(self):
    current = self.head
    while current is not None:
        print("giá trị các node", current.value)
        current = current.next

# HÀM THÊM NODE VÀO ĐẦU
def insert_head(self,value):
    new_node = Node(value)
    # Kiểm tra có node nào chưa, nếu có thì thêm bt chưa có thì lấy làm node đầu tiên
    if self.head is None:
        self.head = new_node
        self.tail = new_node
        return
    new_node.next = self.head
    self.head.pre = new_node
    self.head = new_node
insert_head(doubly_ll, 5)  
print_node(doubly_ll)   
        