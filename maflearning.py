print("Hello MAF")

#numpy

import numpy as np

ar = np.array((1, 2, 3, 4, 5))
print(type(ar))
print(ar)
ar = np.array(14)
print(ar)
ar = np.array([[4,6],[8,8]])
print(ar)
arr = np.array([[[1, 2, 3], [4, 5, 6]], [[1, 2, 3], [4, 5, 6]]])
print(arr)
a=np.array([[[7,87],[8,8]],[[3,7],[7,9]],[[0,9],[7,8]]])
print(a)
print(a.ndim)
print(a[1,1,0])
print(a[-2,-1,-2])
print(a[1:2])
print(a[1:])
print(a[:2])
print(a[::])
print(a[::2])
print(a[1,0,::])
