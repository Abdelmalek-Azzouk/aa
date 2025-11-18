import numpy as np
import math
import pandas as pd
import matplotlib.pylab as plt

x = np.arange(-10, 10.1, 0.1)
n = len(x)

fct = input("Step, Linear, ReLU, Sigmoid, Tanh: ")

if fct.lower() == "step":
    y = np.where(x<0, 0, 1)
    plt.plot(x,y)

elif fct.lower() == "linear":
    y = x
    plt.plot(x,y)
    
elif fct.lower() == "relu":
    y = np.where(x<0, 0, x)
    plt.plot(x,y)
    
elif fct.lower() == "sigmoid":
    y = 1/(1+np.exp(-x))
    plt.plot(x,y)
    
elif fct.lower() == "tanh":
    y = (np.exp(x)-np.exp(-x))/(np.exp(x)+np.exp(-x))
    plt.plot(x,y)
else:
    print("wrong function ")
    exit()
    

plt.title(f"{fct} Activation Function")
plt.xlabel("x")
plt.ylabel("y")
plt.grid(True)
plt.show()