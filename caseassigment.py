import numpy as np
# 4}
# import numpy as np
# a=np.zeros(10)
# print(a)


# vowles=np.array(["a","e","i","o","u"])
# print(a)


# ones=np.ones((2,5),dtype="int64")
# print(a)

# myarray1=np.array([2.7,-2,-19,0,3.4,99.9,10.6,0,13])
# print(np.reshape(myarray1,(3,3)))


# myarray2=np.arange(4,61,4).reshape(3,5)
# print(myarray2)





# 5}
# zeros=np.zeros(10)
# vowles=np.array(["a","e","i","o","u"])
# ones=np.ones((2,5),dtype="int64")
# myarray1=np.array([[2.7,-2,-19],[0,3.4,99.9],[10.6,0,13]])
# myarray2=np.arange(4,61,4).reshape(3,5)


# print(np.ndim(zeros))
# print(np.shape(zeros))
# print(np.size(zeros))
# print(type(zeros))
# print(zeros.itemsize)



# print(np.ndim(vowles))
# print(np.shape(vowles))
# print(np.size(vowles))
# print(type(vowles))
# print(vowles.itemsize)



# print(np.ndim(ones))
# print(np.shape(ones))
# print(np.size(ones))
# print(type(ones))
# print(ones.itemsize)


# print(np.ndim(myarray1))
# print(np.shape(myarray1))
# print(np.size(myarray1))
# print(type(myarray1))
# print(myarray1.itemsize)



# print(np.ndim(myarray2))
# print(np.shape(myarray2))
# print(np.size(myarray2))
# print(type(myarray2))
# print(myarray2.itemsize)




# b}
# print(np.reshape(ones,(10,)))


# c}
# print(vowles[1:3])

# d}
# print(myarray1[1:3])


# e}
# print(myarray1[:,:2])


# f}
# print(myarray1[1:3,0])




# 6]

# zeros=np.zeros(10)
# vowles=np.array(["a","e","i","o","u"])
# ones=np.ones((2,5),dtype="int64")
# myarray1=np.array([2.7,-2,-19,0,3.4,99.9,10.6,0,13])
# myarray2=np.arange(4,40,4)



# a]
# print(ones/3)


# b]
# print(myarray1+myarray2)



# c]
# newarray=myarray1-myarray2
# print(array3)

# d]
# print(myarray1*myarray2)



# e]
# myarray3=myarray1*myarray2
# print(myarray3)



# f]
# print(myarray1/myarray2)


# g]
# print((myarray1**3)/2)


# h]

# import math
# result = np.round(np.sqrt(myarray2) / 2, 2)
# print(result)




# 7]
zeros=np.zeros(10)
vowles=np.array(["a","e","i","o","u"])
ones=np.ones((2,5),dtype="int64")
myarray1=np.array([[2.7,-2,-19],[0,3.4,99.9],[10.6,0,13]])
myarray2=np.arange(4,61,4).reshape(3,5)

# a]
# print(ones.T)
# print(myarray2.T)

# b]
# print(sorted(vowles,reverse=True))

# c]
# a=np.sort(myarray1,axis=1)
# print(a.T)


# 8]
myarray2a,myarray2b,myarray2c,myarray2d,myarray2e=np.split(myarray2,5,axis=1)
# print(myarray2a)
# print(myarray2b)
# print(myarray2c)
# print(myarray2d)
# print(myarray2e)


# b]
# zerosa , zerosb , zerosc , zerosd,zerose =np.split(zeros,[2,5,7,8])
# print(zerosa)
# print(zerosb)
# print(zerosc)
# print(zerosd)
# print(zerose)


# c]
# sumarray=np.concatenate([myarray2a,myarray2b,myarray2c],axis=1)
# print(sumarray)


# 9]
# myarray4=np.reshape(np.arange(-1,3,0.25),(4,4))
# print(myarray4)

# 10]
# print(myarray4.sum())


# print(myarray4.sum(axis=0))

# print(myarray4.sum(axis=1))

# print(myarray4.max())

# print(myarray4.min(axis=0))

# print(myarray4.mean())

# print(myarray4.std(axis=1))



# 11]


# 1]
iris=np.loadtxt("D:/pythonnnnn/numpy/iris.data",delimiter=",",dtype="str")
# print(iris)

# 2]

# iris=np.delete(iris,3,axis=1)
# print(iris)


# 3]
# print(np.shape(iris))


# 4]
iris1 ,iris2,iris3= np.split(iris,[50,100])

# 5]
# print(iris1)
# print(iris2)
# print(iris3)


# 6]

# header = np.array([
#     "sepal length",
#     "sepal width",
#     "petal length",
#     "petal width",
#     "Species No"
# ])


# 7]
# print(header)


# 8
# iris_max=np.max(iris[:, 0:4].astype(float),axis=0)
# iris_min=np.min(iris[:, 0:4].astype(float),axis=0)
# iris_mean=np.mean(iris[:, 0:4].astype(float),axis=0)
# iris_std=np.std(iris[:, 0:4].astype(float),axis=0)
# print("Max values:", iris_max)
# print("Min values:", iris_min)
# print("Mean values:", iris_mean)
# print("Standard Deviation values:", iris_std)



# 9]
# iris1_max=np.max(iris1[:, 0:4].astype(float),axis=0)
# iris1_min=np.min(iris1[:, 0:4].astype(float),axis=0)
# iris1_mean=np.mean(iris1[:, 0:4].astype(float),axis=0)
# iris1_std=np.std(iris1[:, 0:4].astype(float),axis=0)
# print("Max values iris1:", iris1_max)
# print("Min values iris1: ", iris1_min)
# print("Mean values iris1:", iris1_mean)
# print("Standard Deviation values iris1:", iris1_std)



# iris2_max=np.max(iris2[:, 0:4].astype(float),axis=0)
# iris2_min=np.min(iris2[:, 0:4].astype(float),axis=0)
# iris2_mean=np.mean(iris2[:, 0:4].astype(float),axis=0)
# iris2_std=np.std(iris2[:, 0:4].astype(float),axis=0)
# print("Max values iris2:", iris2_max)
# print("Min values iris2: ", iris2_min)
# print("Mean values iris2:", iris2_mean)
# print("Standard Deviation values iris2:", iris2_std)


# iris3_max=np.max(iris3[:, 0:4].astype(float),axis=0)
# iris3_min=np.min(iris3[:, 0:4].astype(float),axis=0)
# iris3_mean=np.mean(iris3[:, 0:4].astype(float),axis=0)
# iris3_std=np.std(iris3[:, 0:4].astype(float),axis=0)
# print("Max values iris3:", iris3_max)
# print("Min values iris3: ", iris3_min)
# print("Mean values iris3:", iris3_mean)
# print("Standard Deviation values iris3:", iris3_std)




# 10]
# print(np.min(iris1[:, 0:4].astype(float),axis=0))
# print(np.min(iris2[:, 0:4].astype(float),axis=0))
# print(np.min(iris3[:, 0:4].astype(float),axis=0))


# 11]
# virginicaavg=np.average(iris3[:,1].astype(float),axis=0)
# setosaavg=np.average(iris1[:,1].astype(float),axis=0)
# versicoloravg=np.average(iris2[:,1].astype(float),axis=0)
# print("Average sepal width of virginica:", virginicaavg)
# print("Average sepal width of setosa:", setosaavg)
# print("Average sepal width of versicolor:", versicoloravg)



# 12]
# setosaavg=np.average(iris1[:,2].astype(float),axis=0)
# versicoloravg=np.average(iris2[:,2].astype(float),axis=0)
# print("Average petal length of setosa:", setosaavg)
# print("Average petal length of versicolor:", versicoloravg)


# 13]
# setosaavg=np.average(iris1[:,3].astype(float),axis=0)
# virginicaavg=np.average(iris3[:,3].astype(float),axis=0)
# print(virginicaavg)
# print(setosaavg)

# 14

# iris_avg=np.mean(iris[:,:4].astype(float),axis=1)
# np.savetxt("D:/pythonnnnn/numpy/irismeanvalues.txt",iris_avg,delimiter=",")
# print("save successfully")

# 15]

# iris_stat=np.max(iris[:,:4].astype(float),axis=0),np.average(iris[:,:4].astype(float),axis=0),np.min(iris[:,:4].astype(float),axis=0)
# np.savetxt("D:/pythonnnnn/numpy/irisstat.txt",iris_stat,delimiter=",")
# print("save succesfully")