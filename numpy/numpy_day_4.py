#ARRAY OPERATION
'''
1. Arithmetric operation
    Arithmetic operations in NumPy are used to perform mathematical 
calculations on array elements, such as addition, subtraction, multiplication, and division. 
    (-,+,*,/,//,**)
2. Arithmetic with scalars
    A scalar is a single value ,such as 2,10,or 3.5 
numpy allows you to perform arithmetric between an array and a scalar. The operation is applied to every element of the array.
'''
import numpy as np
print("Arithmetric operation example")
a=np.array([10,20,30,40])
b=np.array([10,20,30,40])
print(a+b)

print("Arithmetric with scalar example")
c=np.array([10,20,30,40,50])
print(c+15)
print(c*2)

'''
3. Comparison operators
   Comparison operators in NumPy are used to compare array elements and return Boolean values 
(True or False) based on the given condition.
   (==,!=,<,>,>=,<=)
'''
print("comparison operators example")
d=np.array([10,20,30,40,50])
print(d>25)
print(a==20)

'''
4. Logical operation
   Logical operators in NumPy are used to combine or reverse conditions and return Boolean values (True or False).
   syntax:
        np.logical_and()
        np.logical_or()
        np.logical_not()
        np.logical_xor()
'''
print("logical operation example")
e=np.array([10,20,30,40,50])
result=np.logical_and(a>15,a<45)
print(result)

#AGGREGATE FUNCATIONS (sum(),min(),max())
'''
5. aggregate function syntax:
                    np.sum() -calculate the sum
                    np.min() -find the min
                    np.max() -find the max
'''
print("aggregate function example")
f=np.array([10,20,30,40,50])
print(np.sum(f))
print(np.min(f))
print(np.max(f))

'''
6. Statistical Operations in NumPy
     Statistical operations in NumPy are used to calculate and analyse numerical data in an array.

mean()	Calculates the average value of array elements.
median()	Finds the middle value of sorted array elements.
std()	Calculates the standard deviation to measure data spread.
var()	Calculates the variance to measure how far values spread from the mean.
argmin()  returns the index of the minimum value.
argmax()  return the index of the maximum value.
'''
print("statistical operations example")
g=np.array([10,20,30,40,50])
print(np.mean(g))
print(np.median(g))
print(np.std(g))
print(np.var(g))
print(np.argmin(g))
print(np.argmax(g))

# Other important functions using in numpy
'''
7.  Sort and argsort
sort()  returns a sorted copy of an array
argsort() return sorting indices
'''
print("sort and argsort example")
h=np.array([40,30,50,20,10])
print(np.sort(h))
print(np.argsort(h))

'''
8. unique , where , any , all

unique()  returns the unique value value in an array, removeing repeated occurrence
where()   it can be used to find the indices of elements that satisfy a condition or to choose between two values based on a condition.
any()     return true if at least one element is true
all()     return true only if every element is true
'''
i=np.array([40,50,60,20,60,40,70,80,])
print(np.unique(i))
print(np.where(i>60))
print(np.any(i>35))
print(np.all(i>25))

'''
9. Axis operations - axis=0 and axis=1
what is axis?
  an axis repersents a dimension of an array for a 2d array.
    axis=0  operates down the rows, producing a result for each column
    axis=1  operates across the columns , producing a result for each row
'''
print("axis operation example")
j=np.array([[10,20,30],[40,50,60],[70,80,90]])
print(np.sum(j,axis=0))
print(np.sum(j,axis=1))