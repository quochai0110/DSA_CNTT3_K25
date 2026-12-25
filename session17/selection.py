numbers = [7, 1, 3, 5, 8]

n = len(numbers)
for i in range(n-1):
    min_index = i 
    for j in range(i+1,n):
        if numbers[j] < numbers[min_index]:
            min_index = j
        
    # Trước khi đổi chỗ thì kiểm tra min_index xem có khác i hay không thì mới đổi chỗ
    if min_index !=i:
        temp = numbers[i]
        numbers[i] = numbers[min_index]
        numbers[min_index] = temp
print("mảng sau khi sắp xếp:", numbers)