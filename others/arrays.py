import numpy as np

#defining array 1
a = np.array([[1, 2],
             [3, 4]])

#defining array 2
b = np.array([[4, 3],
             [2, 1]])

#adding 1 to every element in array 1
print("adding 1 to every element in array 1: ", a + 1)

#subtrcting 2 from every element in array 2
print("subtracting 2 from every elemet in array2:", b - 2)

#sum of array elements
#performing unary operations
print("\nSum of all array elements: ", a.sum())

#adding two arrays
#performing binary operations
print("\nArray sum:\n ", a + b)