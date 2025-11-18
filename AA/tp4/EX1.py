import numpy as np
import pandas as pd
import matplotlib.pylab as plt

i = np.array([0, 1, 1])
w = np.array([1.2, 0.6, 0.6])

b = i*w
p = np.sum(b) + (-1)
print(p)

if p>0:
    print("He goes")
else:
    print("He doesn't go")