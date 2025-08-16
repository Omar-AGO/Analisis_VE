# -*- coding: utf-8 -*-
"""
Created on Fri Aug 15 22:21:37 2025

@author: omrol
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import warnings
warnings.filterwarnings('ignore')

df = pd.read_csv("C:\\Users\\omrol\\Downloads\\cars.csv", encoding="ISO-8859-1")
display(df)

df.head()

print("%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%")
print("          Información del Dataset ")
print("%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%")
df.info()

display(df.groupby('YEAR').size())
sns.catplot(x="YEAR", data=df, kind="count")
sns.catplot(x="Size", data=df, kind="count",aspect=2.1)

df['Make'] = df['Make'].str.replace('CHEVROLET','Chevrolet')
df['Make'] = df['Make'].str.replace('KIA','KIA')
df['Make'] = df['Make'].str.replace('TESLA','Tesla')
df['Make'] = df['Make'].str.replace('NISSAN','Nissan')
df['Make'] = df['Make'].str.replace('FORD','Ford')
df['Make'] = df['Make'].str.replace('BMW','BMW')
df['Make'] = df['Make'].str.replace('MITSUBISHI','Mitsubishi')
df['Make'] = df['Make'].str.replace('SMART','Smart')
display(df.groupby(['Make']).sum())

#df_cars.horsepower = df_cars.horsepower.str.replace('?','NaN').astype(float) #datos tipo objeto .str
df.km.fillna(df.km.mean(),inplace=True)
df.km = df.km .astype(int)
print("%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%")
print(" Después de la limpieza y tipos de datos")
print("%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%")
df.info()

display(df.describe().round(2))

meankm = df['km'].mean()
df['km'] = df['km'].fillna(meankm)#rellena con la media de los Kilometros

print("Oblicuidad: %f" %df['TIMEH'].skew())
print("Kurtosis: %f" %df['TIMEH'].kurt())

df['g/km'] = df['g/km'].replace({0: 'null'})
df.head()

df['TIMEH'] = df['TIMEH'].replace({4: 'four',5: "five",6: "six",7: "seven",8: "eight",10:"ten",12:"twelve"})
df.head()

cData = pd.get_dummies(df, columns=['TIMEH'])
cData

df_cars = df.drop('Make',axis=1)
df_cars

sns_plot = sns.distplot(df_cars["km"])

fig, ax = plt.subplots(figsize = (7, 7))
sns.countplot(x = df.TIMEH.values, data=df)
labels = [0,0,0,0,0,0,0]
labels[0] = "four"
labels[1] = "five"
labels[2] = "six"
labels[3] = "seven"
labels[4] = "eight"
labels[5] = "ten"
labels[6] = "twelve"
ax.set_xticklabels(labels)
ax.set_title("Tiempo de autonomia")
plt.show()

fig, ax = plt.subplots(6, 2, figsize = (15, 13)) #boxplot: diagrama de caja donde en la liena se encuentra la mediana
sns.boxplot(x= df["km"], ax = ax[0,0]) #distplot:muestra la frecuencia a traves de un histograma y la curva representa la distribucion estiada
sns.distplot(df['km'], ax = ax[0,1])
sns.boxplot(x= df["(kW)"], ax = ax[1,0])
sns.distplot(df['(kW)'], ax = ax[1,1])
sns.boxplot(x= df["CITY (kWh/100 km)"], ax = ax[2,0])
sns.distplot(df['CITY (kWh/100 km)'], ax = ax[2,1])
sns.boxplot(x= df["HWY (kWh/100 km)"], ax = ax[3,0])
sns.distplot(df['HWY (kWh/100 km)'], ax = ax[3,1])
sns.boxplot(x= df["COMB (kWh/100 km)"], ax = ax[4,0])
sns.distplot(df['COMB (kWh/100 km)'], ax = ax[4,1])
sns.boxplot(x= df["YEAR"], ax = ax[5,0])
sns.distplot(df['YEAR'], ax = ax[5,1])
plt.tight_layout()

D1=df[["km","(kW)","COMB (kWh/100 km)","YEAR","COMB (Le/100 km)"]]
 #donde 1 indica una correlacion cercana, -1 una correlacion negativa fuerte y 0 o cercana poca o ninguna relacion
correlacion=D1.corr()
plt.figure(figsize=(9,7))
sns.heatmap(correlacion, annot=True, cmap='coolwarm', fmt='.2f', linewidths=0.5)
plt.title('Mapa de Calor - Correlación entre Variables')
plt.show()