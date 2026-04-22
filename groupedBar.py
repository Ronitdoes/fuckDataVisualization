import matplotlib.pyplot as plt
import numpy as np

cat=['a','b','c']
group1=[5,10,15]
group2=[20,25,30]

x=np.arange(len(cat))
width=0.2
plt.bar(x-width/2,group1,width,color='red',label='group1')
plt.bar(x+width/2+0.01,group2,width,color='blue',label='group2')
plt.xlabel('Categories')
plt.ylabel('Values')
plt.xticks(x,cat)
plt.legend()
plt.show()
