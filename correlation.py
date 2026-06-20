import numpy as np
import math

x=np.array([4,8,12,16])
y=np.array([5,10,15,20])


sumx=sum(x)
sumy=sum(y)


sqx=sum(x*x)
# print(sqx)
sqy=sum(y*y)

xy=sum(x*y)

d=((len(x)*sqx)-((sumx)**2))*((len(x)*sqy)-(sumy**2))

r=((len(x)*xy)-(sumx*sumy))/math.sqrt(d)

print(r)
