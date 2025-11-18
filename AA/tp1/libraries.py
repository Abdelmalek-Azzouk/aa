import numpy as np

array = np.array([1,2,3,4,5])
print(array)

print("Sum:", np.sum(array))
print("Mean:", np.mean(array))


import pandas as pd
#creat a simple dataframe
data = {'Name':['Ali','Karima','Omar'],
    'Age':[24,27,22],
    'Score':[88,92,95]}

df = pd.DataFrame(data)
print(df)

#Acess a column
print(df['Name'])