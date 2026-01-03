import numpy as np

arr=np.array([1,2,3,4,5])
print(arr)

arr2=np.array([[1,2,3,4,5],[6,7,8,9,10]])
print(arr2)

###Special array functions

print(np.zeros((3,4))) 

print(np.ones((2,3)))

print(np.arange(1,10,2))

arr3=np.arange(1,10)
print(arr3)

print(np.linspace(0,10,5))

print(np.eye(4))

###Array attributes

arr2=np.array([[1,2,3,4,5],[6,7,8,9,10]])

print(arr2.ndim)  ###Number of dimensions

print(arr2.shape)

print(arr2.size) 

print(arr2.dtype)

print(arr2[1,1:3])



