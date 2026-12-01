'''
INTRODUCTION OF NUMPY

  Numpy is a open source python library used to perform mathematical 
and numercial operation efficiently.

why do we use numpy?

-Fast  calculation             -multidimential array
-satistical calculation        -vectorization

Application of numpy

-Data science            -ML       
-AL                      -Scientific computing

what is array?
  Array is collection os element stored in a structured format.
'''
print("NUMPY LEVEL 1")
print("numpy version check to use np.version")
import numpy as np
print(np.__version__)       #check the numpy version


print("Creation of numpy")
'''
creating of array
  A array is a data structure that stores multiple element in a organized way.

what is ndarray?
  Ndarray is the main data structure provided bu numpy  
for storing element in a multidimensional array.
'''
print("ndarray")
a=np.array([10,20,30,40])
print(a)
print(type(a))

#Creating 1D,2D,3D array 
'''
1d 
    one dimentional array contains element arranged along a single dimension  (row)

2d 
    Two dimentional array arranges elements in rows and colums   (rows and colums)
3d
    Three simentional array contains elements organized across three dimentions  (rows ,colums and blocks)
'''
#example 1d array
one=np.array([10,20,30,40,50,60])
print(one)
print(one.ndim)
print(one.shape)

#example 2d array
two=np.array([[10,20],[30,40],[50,60]])
print(two)
print(two.ndim)
print(two.shape)

#example 3d array
three=np.array([
    [[10,20],[30,40]],
    [[50,60],[70,80]]
    ])
print(three)
print(three.ndim)
print(three.shape)

print("array function")
'''
what is array function?
  The array() function is used to create a numpy array fromm 
python list ,tuple, or other supported sequence
'''
print("array function")

#arange function
'''
arange()
  create a numpy array containing a sequence of value, using a starting value, a stopping value.
'''

print("1. arrange function")
arr=np.arange(1,6)
print(arr)

#Zeros and ones
'''
Zeros()
  create numpy array which every element is initialized to zero

ones()
   create numpy array which every element is initialized to ones
'''
print("2.Zeros")
brr=np.zeros((2, 3), dtype=float)
print(brr)

print("3.ones")
crr=np.ones((2,3),dtype=float)
print(crr)

#Full and Empty
'''
Full()
  create a numpy array of a speified shap and fills every element with the value you provide

Empty()
  create an array without initializing its element to a particular value
'''

print("4. full")
drr=np.full(5,7)
print(drr)

print("5. empty")
err=np.empty(3)
print(err)

#eye
'''
eye()
  create a two-dimentional array with ones along a specfied  diagonal and zeros
'''
print("6. eye")
frr=np.eye(3,dtype=int)
print(frr)

#linespace
'''
linespace()
  creates a specfied no. of evenly spaced values between a starting value and a ending value
'''
print("7. linespace")
grr=np.linspace(1,10,num=5)
print(grr)

