import pandas as pd  
import numpy as np
import matplotlib.pylab as plt

dflab2 = pd.read_csv('C:/Users/AmaTek/Documents/M1/AA/tp3/students.csv')
print(dflab2.head())
dflab2.duplicated() 
duplicates = dflab2.duplicated() 
print(dflab2[duplicates])
print(f"Number of duplicate rows: {duplicates.sum()}") 
dflab2_cleaned = dflab2.drop_duplicates() 
dflab2.drop_duplicates(inplace=True) 
print(dflab2_cleaned)

missing_values = dflab2.isnull().sum() 
print(missing_values) 

dflab2['Score'] = dflab2['Score'].fillna(dflab2['Score'].mean())
print(dflab2.isnull().sum()) 
dflab2= dflab2.dropna() 
print(dflab2.isnull().sum()) 

print(dflab2)

from sklearn.preprocessing import MinMaxScaler 
scaler = MinMaxScaler() 
dflab2['Age'] = scaler.fit_transform(dflab2[['Age']]) 
print(dflab2.head()) 


from sklearn.preprocessing import LabelEncoder 
encoder = LabelEncoder() 
dflab2['Gender'] = encoder.fit_transform(dflab2['Gender']) 
print(dflab2.head())
df_one_hot = pd.get_dummies(dflab2, columns=['City'], drop_first=True) 
print(df_one_hot) 






plt.subplot(1, 2, 1)


plt.hist(dflab2_cleaned['Age'], bins=10, color='blue')
plt.xlabel('Age')
plt.ylabel('Frequency')
plt.title('Age Before')

plt.subplot(1, 2, 2)
plt.hist(df_one_hot['Age'], bins=10, color='red')
plt.xlabel('Age')
plt.ylabel('Frequency')
plt.title('Age After')

plt.tight_layout()
plt.show()