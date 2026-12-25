""" 
Sắp xếp chọn

"""
numbers = [7, 3, 1, 8, 5]
n= len(numbers)
min_index = 0
#  tìm phần tử nhỏ nhất đưa về đầu
for i in range(1,n):
    if numbers[i] < numbers[min_index]:
        min_index = i 
temp = numbers[0]
numbers[0] = numbers[min_index]
numbers[min_index] = temp
print("min_index", min_index) 

