import matplotlib.pyplot as plt

x=[1,2,3,4]
y1=[2,4,6,8]
y2=[3,6,9,12]

plt.plot(x,y1,color='red',marker='o')
plt.plot(x,y2,color='blue',marker='o')

plt.xlabel('X-AXIS')
plt.ylabel('Y-AXIS')
plt.title('Multiple line plot')
plt.grid(True)
plt.show()