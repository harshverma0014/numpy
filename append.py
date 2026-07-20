import numpy as np
import pandas as pd

dect1={"peter":{"maths":80,"english":90,"science":70},
       "john":{"maths":70,"english":80,"science":60}}
dect2={"petr":{"maths":80,"english":90,"science":70},
       "jon":{"maths":70,"english":80,"science":60}}
dect1=pd.DataFrame(dect1)
dect2=pd.DataFrame(dect2)
print(dect1)
print(dect2)
dect3=pd.concat([dect1,dect2],axis=1)
print(dect3)