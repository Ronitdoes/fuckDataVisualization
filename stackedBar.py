import matplotlib.pyplot as plt
import numpy as np

cat=['a','b','c']
group=[5,10,20]
group2=[30,35,40]

plt.bar(cat,group,label='group1',color='red',width=0.2)
plt.bar(cat,group2,bottom=group,label='group2',color='blue',width=0.2)
plt.xlabel('categories')
plt.ylabel('values')
plt.title('Stacked bar chart')
plt.legend()
plt.show()