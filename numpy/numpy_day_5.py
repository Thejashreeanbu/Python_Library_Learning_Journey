# NUMPY ARRAY MANIPULATION
'''
what is array manipulation?
  Array manipulation means changing the structure, shape, or 
arrangement of an array without necessarily changing its data.
'''
# 1. CHANGING ARRAY SHAPE
'''
reshape()-changes the shape of an array.
flatten()- Converts a multidimensional array into a 1D copy.
ravel()-Converts an array into a 1D array, usually as a view when possible.
ndim-Returns the number of dimensions.
resize()-returns a new array with the requested shape.
'''
print("changing array size")
import numpy as np
arr=np.array([1,2,3,4,5,6])
a=arr.reshape(2,3)
print(a)
print(a.shape)

b=arr.resize(2,3)
print(b)

brr=np.array([[1,2,3],[4,5,6]])
c=brr.flatten()
d=brr.ravel()
print(c)
print(d)
print(c.ndim)

#2. TRANSPOSE OPERATIONS
'''
what is trsnsposing?
   trsnsposing means converting rows into columns and columns into rows.
transpose() - Changes the arrangement of array axes.
.T - Returns the transpose of an array.
'''
e=brr.T
f=np.transpose(brr)
print(e)
print(f)

#3. JOINING ARRAY
'''
Joining Arrays
 concatenate() - Joins arrays along an existing axis.
 stack() - Joins arrays along a new axis.
 hstack() - Joins arrays horizontally.
 vstack() - Joins arrays vertically.
 dstack() - Joins arrays along the third axis.
'''

crr=np.array([1,2,3])
drr=np.array([4,5,6])
g=np.concatenate((crr,drr))
h=np.stack((crr,drr))
i=np.vstack((crr,drr))
j=np.hstack((crr,drr))
k=np.dstack((crr,drr))

#4. SPLITTING ARRAYS
'''
split() - Splits an array into equal sections.
array_split() - Splits an array into sections that may be unequal.
hsplit() - Splits an array horizontally.
vsplit() - Splits an array vertically.
dsplit() - Splits an array along the third axis.
'''
err=np.array([10,20,30,40,50,60])
irr = np.array([[10, 20, 30, 40],
              [50, 60, 70, 80]])
jrr = np.array([[10, 20],
              [30, 40],
              [50, 60],
              [70, 80]])
krr = np.array([[[1, 2], [3, 4]],
              [[5, 6], [7, 8]]])
l = np.split(err, 3)
m = np.array_split(err, 3)
n = np.hsplit(irr, 2)
o = np.vsplit(jrr, 2)
p = np.dsplit(krr, 2)

print(l)
print(m)
print(n)
print(o)
print(p)

#5. ADDING AND REMOVING ELEMENTS
'''
append() - Adds elements to an array.
insert() - Inserts elements at a specified position.
delete() - Removes elements from an array.
'''
frr=np.array([10,20,30,40,50])
q=np.append(frr,60)
r=np.insert(frr,2,99)
s=np.delete(frr,2)

#6. OTHER ARRAY MANNIPULATION FUNCTIONS
'''
flip() - Reverses the order of elements.
fliplr() - Reverses an array from left to right.
flipud() - Reverses an array from top to bottom.
roll() - Shifts array elements.
rot90() - Rotates an array by 90-degree steps.
repeat() - Repeats elements of an array.
tile() - Repeats an entire array.
'''
grr=np.array([10,20,30,40])
hrr=np.array([[10,20,30],[40,50,60]])
print(np.flip(grr))
print(np.fliplr(hrr))
print(np.flipud(hrr))
print(np.roll(a,2))
print(np.rot90(hrr))
print(np.repeat(grr,2))
print(np.tile(grr,2))

