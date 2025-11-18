import pandas as pd

dflab1 = pd.read_csv('Salary_Data.csv')
print(dflab1.head())

import matplotlib.pyplot as plt

#Simple Line plot with matplotlib
plt.plot(dflab1['YearsExperience'],dflab1['Salary'], 'o-')
plt.xlabel('Experience')
plt.ylabel('Salary')
plt.title('Experience vs Salary')
plt.show()

#Histogram with Matplotlib
plt.hist(dflab1['YearsExperience'], bins=10, alpha=0.7, color='blue')
plt.xlabel('Experience')
plt.ylabel('Frequency')
plt.title('Experience distribution')
plt.show()