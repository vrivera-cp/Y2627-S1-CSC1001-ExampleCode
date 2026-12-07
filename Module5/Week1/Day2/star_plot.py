import matplotlib.pyplot as plt
import numpy as np

plt.style.use('dark_background')

data = np.loadtxt('hygdata_v42.csv', skiprows=1, usecols=(7, 8, 13), delimiter=',')

data = data[data[:, 2] < 7, :]
data[:, 2] = data[:, 2] - min(data[:, 2]) + 1
fig, ax = plt.subplots(figsize=(8, 4.5))
fig.suptitle("HYG Database Stars")

ax.set_xlabel('Right Ascension')
ax.set_ylabel('Declination')

ax.scatter(data[:, 0], data[:, 1], s=2 / data[:, 2], c='white')

plt.show()
