""" 

DANH SÁCH LIÊN KẾT ĐƠN
1. Hiểu về cấu trúc
2. Triển khai
3. Thao tác

"""


# KHỞI TẠO CÁC NODE
class Node:
    def __init__(self, value):
        self.value = value
        self.next  = None 
node_1 = Node(10)
node_2 = Node(20)
node_3 = Node(30)
print("node đầu tiên", node_1.__dict__)
node_1.next = node_2
node_2.next = node_3
#  KHỞI TẠO DANH SÁCH LIÊN KẾT
class SinglyLinkedList:
    def __init__(self):
        self.head = node_1
        self.tail = node_1
    
linked_list = SinglyLinkedList()
# HIỂN THỊ , IN RA CÁC NODE
def show_node(list):
    current = list.head
    while current is not None:
        print("giá trị các node",current.value)
        current = current.next
    list.tail = current
    return

# THÊM PHẦN VÀO TRONG NODE
# THÊM PHẦN TỬ VÀO ĐẦU DANH SÁCH LIÊN KẾT

""" 
    Các bước làm thêm vào đầu
    1. Tạo node
    2. gán lại Head
    3. new_node trỏ đến self.head

"""
def insert_head(list, value):
    new_node = Node(value)
    # kiểm tra có node nào chưa nếu chưa có thì lấy new_node làm node đầu tiên
    if list.head is None:
        list.head = new_node
        list.tail = new_node
        return
    new_node.next = list.head
    list.head = new_node
insert_head(linked_list, 5)

# HÀM THÊM PHẦN TỬ VÀO CUỐI
def insert_tail(list, value):
    new_node = Node(value)
    current = list.head
    while current.next  is not None:
        current = current.next
    current.next = new_node
    new_node.next = None
insert_tail(linked_list, 40)
show_node(linked_list)
    