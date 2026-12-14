""" 

List: 

"""
numbers = [10, 20, 30, 40, 50, 60]
print("địa chỉ phần tử đầu tiên: ", id(numbers[0]))
print("địa chỉ phần tử thứ hai: ", id(numbers[1]))
print("địa chỉ phần tử thứ 3: ", id(numbers[2]))
# print("địa chỉ phần tử thứ 4: ", id(numbers[3]))
# print("địa chỉ phần tử thứ 5: ", id(numbers[4]))
print("sức chứa của mảng numbers là : ", numbers.__sizeof__())