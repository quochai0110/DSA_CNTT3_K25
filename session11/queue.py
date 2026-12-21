class Queue:
    def __init__(self,capacity):
        # sức chứa của hàng đợi
        self.capacity = capacity
        # số lượng phần tử trong hàng đợi
        self.size = 0
        self.data = [None] * capacity
        self.front = 0
        
        
        pass