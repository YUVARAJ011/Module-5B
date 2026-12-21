import numpy as np

rows = int(input("Enter number of rows: "))
cols = int(input("Enter number of columns: "))
data = []
for i in range(rows):
    row = list(map(int, input(f"Enter row {i + 1} elements separated by space: ").split()))
    data.append(row)

arr = np.array(data)
new_col = list(map(int, input("Enter new second column elements separated by space: ").split()))
arr = np.delete(arr, 1, axis=1)
arr = np.insert(arr, 1, new_col, axis=1)
print("Updated array:")
print(arr)
