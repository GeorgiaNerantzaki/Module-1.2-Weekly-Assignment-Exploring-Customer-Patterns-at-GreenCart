import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from datetime import datetime


#load the excel file
excel  = pd.ExcelFile('./churn.xlsx')
#read its first sheet of the excel file
df = pd.read_excel(excel, sheet_name=0, header=1)
#convert it to csv 
df.to_csv("churn.csv", index=False)

#Load and Inspect the Dataset
#cols = ['CustomerId', 'Surname', 'CreditScore', 'Geography', 'Gender', 'Age', 'Tenure', 'Balance', 'NumOfProducts', 'HasCrCard', 'IsActiveMember', 'EstimatedSalary', 'Exited']
dt = pd.read_csv("./churn.csv", index_col=False)
print(dt)
print("column data types: \n", dt.dtypes)
missing_values = dt.isna().sum()
print("missing values: \n", missing_values)
#descriptive analytics
dt.describe()
print("descriptive analytics: \n", dt.describe())
print("estimated salary min: \n", dt['EstimatedSalary'].min())
dt.isnull().sum()
print("Null values in the dataset: ", dt.isnull().sum())
#Create visualizations
#barplot
exited_data = dt[dt['Exited']==1] 
geography_data = exited_data.groupby("Geography")['Exited'].sum()
plt.figure(figsize=(10,6))
geography_data.plot(kind='bar')
plt.title("Number of Exited Customers by Geography")
print("Geography data: ", geography_data)
plt.show()
#boxplot
plt.figure(figsize=(10,6))
sns.boxplot(x='Exited', y='EstimatedSalary', data=dt)
plt.title("Estimated Salary Distribution for Customers Who Stayed vs. Exited")
plt.show()

exited_data = dt[dt['Exited']==1] 
exited_data_count  = exited_data.shape[0]
print("Total number of customers who left: ", exited_data_count)
age_data = exited_data.groupby("Age")['Exited'].sum()
age_data_mean = exited_data["Age"].mean()
estimated_salary_data_mean = exited_data["EstimatedSalary"].mean()
print("Average age of customers who exited: ", age_data_mean)
print("Average salary of customers who exited: ", estimated_salary_data_mean)
plt.figure(figsize=(10,6))
age_data.plot(kind='bar')
plt.title("Number of Exited Customers by Age")
print("Age data: ", age_data)
plt.show()






