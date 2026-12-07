#BROADCASTING AND VECTORIZATION
'''
WHAT IS BROADCASTING?
   Broadcasting is a numpy mechanism that allow operations between arrays of different shapes when their shapes are compatible.
Broadcasting rules
   Two dimensions are compatible if:
       1. They are equal
       2. One of them is 1  
'''
import numpy as np
print("Dimensions are equal")
a=np.array([10,20,30])
b=np.array([1,2,3])
print(a+b)

print("One dimensions is 1")
c=np.array([[10],[20],[30]])
d=np.array([1,2,3])
print(c+d)

print("Missing dimensions are treated as 1")
print("consider thses shape " \
"      A: (2,3)   B(3,)   -  " \
"      NUMPY  treats the second shape as B: (1,3)")

print("Incompatible dimensions cause an error")
print("this makes the  value error")
e=np.array([10,20,30])
f=np.array([1,2])
print(e+f)

