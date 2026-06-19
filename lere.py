import numpy as np
import math
a=[25,26,32,37,40]
b=np.array(a)
c=np.mean(b)
d=b-c
e=d**2
f=(sum(e)+1)/len(a)
print("population : ",f)

g=math.sqrt(f)
print("standard daviation",g)

