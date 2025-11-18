import numpy as np
import pandas as pd
import matplotlib.pylab as plt

i = np.array([3, -2, 0, -1.5, 1])
w = np.array([1, 2, 3, 4, 1])

b = i*w
print(b)
p = np.sum(b)
print(p)

output = np.tanh(b)
print(output)