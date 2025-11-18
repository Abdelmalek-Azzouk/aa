import numpy as np
import matplotlib.pylab as plt

i = np.array([0, 1, 0])
w = np.array([1.2, 0.6, 0.6])

b = i*w
p = np.sum(b) + (-1)
print(p)

s = (1/(1+np.exp(-p)))
print(s)

if s > 0.5:
    print("He goes")
else:
    print("He doesn't go")