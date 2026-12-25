""" 


"""
numbers = [1, 3, 5, 7, 8]
n= len(numbers)
count = 0
for i in range(n):
    flag = True
    for j in range(n-1-i):
        count= count + 1
        if numbers[j] > numbers[j+1]:
            temp = numbers[j]
            numbers[j] = numbers[j+1]
            numbers[j+1] = temp
            flag = False
    if flag:
        print("mảng đã được sắp xếp")
        break
print("count",count)
print("mảng sau khi sắp xếp tăng dần:", numbers)   