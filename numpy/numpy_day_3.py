#INDEXING AND SLICING IN NUMPY

#Accessing array element
'''
  indexing means accessing a particular element in an array
using its position called an index.

syntax
     array[index]
'''
import numpy as np
a=np.array([10,20,30,40,50,60])
print(a)
print(a[0])
print(a[2])

#Slicing
'''
Slicing
  Selecting a range of element from an array

syntax
     array[start:stop:step]
'''
b=np.array([10,20,30,40,50,60])
print(b)
print(b[:3])
print(b[2:])

#Accessing row and colums in 2d array
'''
syntax
     array[row_index,column_index]     
'''
c=np.array([[10,20,30],[40,50,60],[70,80,90]])
print(c)
print(c[0,1])

#selecting the first row
print("select a first row")
print(c[0])

#selecting the last row
print("selecting a last row")
print(c[-1])

#selecting a first two rows
print("select two rows")
print(c[:2])

#selecting a particular column
'''
selecting a particular column
syntax
     array[:,colum_index]
'''
print(c[:,1])

#slicing a 3d array
'''
slicing a 3d array

syntax
     array[axis0_index,axis1_index,axis2_index]
'''
print("slicing 3d array")
d=np.array([[[1,2,3],[4,5,6]],[[7,8,9],[10,11,12]]])
print(d)
print(d.shape)
print(d[0])
print(d[1,0,2])

'''
Fancy indexing
  Fancy indexing means selecting specifi elements or rows 
by passing a list or array of index positions
'''
print("Fancy Indexing")

e = np.array([[10, 20],
              [30, 40],
              [50, 60],
              [70, 80]])

print(e[[0, 2, 3]])

#Boolean indexing
'''boolean indexing selects array elements using boolean
array containing true are false values.
'''
f=np.array([10,20,30,40,50])
mark=np.array([True,False,True,False,True])
print(f[mark])

#conditional filtering
'''
  conditional filtering means selecting elements that satisfy
one or more conditions it commonly ases boolean indexing
'''
g=np.array([1,2,3,4,5,6,7,8])
result=g[g%2==0]
print(result)