import numpy as np

rows = int(input("Enter number of rows: "))
cols = int(input("Enter number of columns: "))
data = []
for i in range(rows):
    row = list(map(int, input(f"Enter row {i + 1} elements separated by space: ").split()))
    data.append(row)

arr = np.array(data)
sorted_arr = np.sort(arr, axis=0)
print("Original array:")
print(arr)
print("Column-wise sorted array:")
print(sorted_arr)
