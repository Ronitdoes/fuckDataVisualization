import matplotlib.pyplot as plt 

cat=['A','B','C']
val=[23,45,67]

plt.bar(cat,val,color=['red','blue','green'],width=0.8)
plt.xlabel('CATEGORIES')
plt.ylabel('VALUES')
plt.show()