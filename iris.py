import numpy as np
iris=np.loadtxt("D:/pythonnnnn/numpy/iris.data",delimiter=",",dtype="str")
# print(iris[:,0:3])
iris1 ,iris2,iris3= np.split(iris,[50,100])
print(iris1)
print(iris2)
print(iris3)