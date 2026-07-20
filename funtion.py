import numpy as np
# array1=np.array([1,2,3,4,5])
# print(array1.ndim)

# print(array1.shape)


# print(array1.size)

# print(array1.dtype)

# print(array1.itemsize)





# create no array

# array2=np.array([[1,2,3],[4,5,6]],dtype=float)
# print(array2)

# array3=np.zeros((3,4),dtype=int)
# print(array3)

# array4=np.ones((3,4),dtype=int)
# print(array4)


# array7 = np.arange(6)
# array8 = np.arange( -2, 24, 4 )

array3 = np.array([[1, 2, 3], [4, 5, 6]])
# array3.transpose()
# print(array3)
# array3.sort()
# print(array3)

# axis=0 column
# axis =1 row

# L1=np.array([89,78,56])
# L2=np.array([40,60,90])
# A1=np.concatenate((L1,L2),dtype=int,axis=0)
# print(A1) 

# array3.reshape(2,6)
# print(array3)

# z= np.split(A,[2,3])
# print(z)

# b=np.array([1,2,3,4,5,6,7,8,9])
# z=np.hsplit(b,[3,3])
# print(z)

# print(array3.max(axis=0))

# print(array3.min(axis=0))

# print(array3.sum(axis=0))

# print(array3.mean(axis=0))

# print(np.median(array3))

# print(array3.std())

# np.savetxt('data.txt',array3,delimiter=',')

# np.loadtxt('data.txt',delimiter=',')



# numpy2

a=[1,2,3,4]
b=[1,2,3,4]
# r=np.corrcoef(a,b)[0,1]
# print(r)


# variance=np.var(a)
# print(variance)

# p=np.percentile(a,50)
# print(p)

# a=np.array([1,2,3,4,5])
# b=np.where(a>2,1,0)
# print(b)



# data_type =np.dtype([('name','S10'),('age','int'),('height','f4')])
# arr=np.array([('Alice',25,5.5),('Bob',30,6.0),('Charlie',35,5.8)],dtype=data_type)
# print(arr)

# a = np.array([90, 29, 89, 12])
# print("Original array:\n",a)
# sort_ind = np.argsort(a)
# print("Printing indices of sorted data\n",sort_ind)
# sort_a = a[sort_ind]
# print(sort_a)


# b=np.unique([1,2,3,4,5,6,7,8,9,1,2,3])
# print(b)

# a = np.array([4,5,7,30,4,5])
# b=np.argmax(a)
# print(b)



# a=np.zeros((2,3))
# print(a)

# a=np.ones((2,3))
# print(a)

# a=np.full((2,3),1)
# print(a)

# a=np.eye(3)
# print(a)

# a=np.diag([1,2,3])
# print(a)

# a=np.logspace(1,10,10,base=2)
# print(a)


# a=np.meshgrid(np.arange(3),np.arange(3))
# print(a)


# a=np.random.rand(3,3)
# print(a)

# a=np.random.randn(3,3)
# print(a)

# a=np.random.randint(1,10,(3,3))
# print(a)

# a=np.random.choice([1,2,3,4,5],size=(3,3))
# print(a)

# arr=np.linspace(1,10,5)
# print(arr)


# arr=np.logspace(1,10,5)
# print(arr)

# a=[1,2,3,4,5]
# b=[4,5]
# z=np.meshgrid(a,b)
# print(z)



# np.sum(arr)

# np.prod(arr)

# np.cumsum(arr)

# np.cumprod(arr)

# np.diff(arr)

# np.clip(arr, min, max)

# np.round(arr)


# np.floor(arr)

# np.ceil(arr)

# np.mean(arr)

# np.median(arr)

# np.std(arr)

# np.var(arr)

# np.min(arr)

# np.max(arr)

# np.unique(arr)

# np.sort(arr)

# np.reshape(arr, shape)

# np.flatten()

# np.transpose()

# np.swapaxes(arr, axis1, axis2)

# np.concatenate([a, b])

# np.vstack([a, b])

# np.hstack([a, b])

# np.split(arr, indices)


# np.dot(A, B)

# np.matmul(A, B)

# np.linalg.inv(A)

# np.linalg.det(A)