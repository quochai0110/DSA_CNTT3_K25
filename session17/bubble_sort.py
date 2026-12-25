""" 
THUẬT TOÁN SẮP XẾP NỔI BỌT

"""
numbers = [7,1, 3, 8, 5]
# 1 3 7 5 8  SẮP XẾP TĂNG DẦN
n = len(numbers)
for i in range(n-1):
    if numbers[i] > numbers[i+1]:
        # tiến hành đổi chỗ nó 
        temp = numbers[i]
        numbers[i] = numbers[i+1]
        numbers[i+1] = temp
print("numbers",numbers)
        
    
arr = [7, 5]

# arr[0] = arr[1]
# # arr = [5,5 ]
# arr[1] = arr[0] 
temp = arr[0]
arr[0] = arr[1]
arr[1] = temp
print("mảng arr",arr)


