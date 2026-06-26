import numpy as np
# dt= np.dtype([('name','S20'),('marks',int)])
# arr=np.array([('mukesh',200),('john',100)],dtype=dt)
# print(np.sort(arr,order="marks"))


a=np.array([90,78,56,97])
sor=np.argsort(a)
s=a[sor]
print(s)




