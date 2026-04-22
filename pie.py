import matplotlib.pyplot as plt
import numpy as np

cat=['java','python','c++']
val=[60,30,10]

plt.pie(val,labels=cat,autopct='%1.1f%%',startangle=90)
plt.title('ronit lang preference')
plt.axis('equal')
plt.legend()
plt.show()