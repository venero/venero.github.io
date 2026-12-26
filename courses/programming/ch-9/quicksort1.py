def quickSort(data):
    if len(data) >= 2:
        pivot = data[len(data)//2]
        left, right = [], []
        data.remove(pivot)
        for num in data:
            if num >= pivot:
                right.append(num)
            else:
                left.append(num)
        return quickSort(left) + [pivot] + quickSort(right)
    else:
        return data
        
L = [7,4,1,5,8,0,3,2,6,9]
print(quickSort(L))