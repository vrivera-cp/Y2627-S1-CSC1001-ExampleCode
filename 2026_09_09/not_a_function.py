# not_a_function.py

import matplotlib.pyplot as plt
import numpy as np

if __name__ == '__main__':
    x = np.linspace(0, 1, 65)
    y = np.sqrt(x)

    fig, ax = plt.subplots()
    ax.plot(x, y, '.-', c='C0')
    ax.plot(x, -y, '.-', c='C0')
    ax.set_ylabel("$y$")
    ax.set_xlabel("$x$")
    plt.show()
