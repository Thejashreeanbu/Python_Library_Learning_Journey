'''
why do we use the alias np?

The alias makes  the numpy code shorter and easier to read.

Different ways to import numpy

import numpy as np

import numpy

from numpy import mean

from numpy import mean,median 
'''
#NUMPY Array properties and dimensions

'''
what are array properties?
  Array properties are the characteristics or 
features of a numpy array that describe its size,shape,dimensions, 
and data type.

what are array dimensions?
  Array dimensions represent the number of axes or levels in a Numpy array.

Important NumPy Array Properties
 Property	Simple definition
 ndim	Returns the number of dimensions.
 shape	Returns the size of the array along each dimension.
 size	Returns the total number of elements.
 dtype	Returns the data type of array elements.
 itemsize	Returns the memory size of one element in bytes.
 nbytes	Returns the total memory occupied by array elements in bytes.
'''
import numpy as np
print("Array properties and dimensions")

print("1. ndim") #ndim=number of dimensions

a=np.array([[1,2],[3,4]])
print(a.ndim)

print("2. shape") #shape=size of each dimension

b=np.array([[1,2,3],[4,5,6]])
print(b.shape)

print("3. size") #size=total no. of element

c=np.arange(1,6)
print(c.size)

print("4. dtype") #dtype=data type of element

d=np.array([1.4,1.5,1.6])
print(d.dtype)

print("5. itemsize") #itemsize=memory used by each element

e=np.array([1,2,3,4,55,6])
print(e.itemsize)

print("6. astype") #astype=convert data type

f=np.array([1.2,2.8,3.5])
print(f.astype(int))

print("7.reshape") #reshape=change array  shape

g=np.array([1,2,3,4,5,6])
print(g.reshape(2,3))

print("8. flatten") #flatten=return a copy

h = np.array([[1, 2], [2, 3]])
print(h.flatten())

print("9. ravel") #ravel=returns a flattened view when possible; otherwise it creates a copy

print(h.ravel())

print("10 transpose and .T") 
'''
transposing an array changes the order of its  axces. 
for a 2d array this means rows becomes columns and columns becom row.
'''
i=np.array([[1,2,3],[4,5,6]])
print(i.T)
print(np.transpose(i))
