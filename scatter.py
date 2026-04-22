import matplotlib.pyplot as plt
import numpy as np

x=np.random.randn(100)
y=x+np.random.randn(100)*0.5

plt.scatter(x,y,s=60,c='red',edgecolors='black',marker='o')
plt.title('Scatter')
plt.xlabel('x')
plt.ylabel('y')
plt.show()