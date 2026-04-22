import matplotlib.pyplot as plt

# Your data
data = [45, 50, 52, 60, 61, 65, 70, 72, 75, 80, 85, 90]

plt.hist(data, bins=5)

plt.xlabel('Marks')
plt.ylabel('Frequency')
plt.title('Marks Distribution')

plt.show()