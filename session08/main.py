class Node:
    def __init__(self, value):
        self.value = value
        self.next = None

node_1 = Node(10)
node_2 = Node(20)
node_3 = Node(30)
print("nút đầu tiên là ", node_1.__dict__)

# Tạo HEAD cho danh sách
class LinkedList:
    def __init__(self):
        self.head = node_1
        # next của head sẽ tham chiếu đến địa chỉ của node (1) 
        self.head.next = node_2
        # next của nốt 1 phải tham chiếu đến nốt của node (2)
        self.head.next.next = node_3
        # next của nốt 2 phải tham chiếu đến nốt của node (3)
        
linked_list = LinkedList()

# đếm số lượng  node 
def total_node(self):
    total = 0
    current = self.head
    while current is not None:
        total += 1
        current = current.next
    return total
# print("số lượng node là: ", total_node(linked_list))

# hàm in ra giá trị các node
def print_node(self):
    count = 1
    current = self.head
    while current is not None:
        print(f"giá trị của node thứ {count} là:", current.value)
        count += 1
        current= current.next 
    return
# print_node(linked_list)

#  thêm phần tử vào đầu danh sách liên kết 
""" 
 Các bước khi thêm 1 node mới vào đầu danh sách
 B1: Tạo node
 B2: head.next  = new_node
 B3: new_node.next = node_1
"""
def add_node(self, value):
    new_node = Node(value)
    new_node.next = self.head
    self.head = new_node
add_node(linked_list,5)
print("số lượng node là: ", total_node(linked_list))
print_node(linked_list)


    
