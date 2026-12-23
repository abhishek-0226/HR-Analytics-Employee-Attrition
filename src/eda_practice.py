import pandas as pd 
df=pd.read_csv("data/hr_employee_attrition.csv")
#print(df.head())

# print("\nData Shape:")
# print(df.shape)

# print("\nDataset Information:")
# df.info()

# print("\nStatistial Summary:")
# print(df.describe())


#print("Average Employee Age:", df["Age"].mean())
#print(df["Attrition"].value_counts())

#print(df["Attrition"].value_counts(normalize=True) * 100)
#attrition_rate = (df["Attrition"] == "Yes").mean() * 100

#print("Employee Attrition Rate:", round(attrition_rate, 2), "%")
print(df["Department"].value_counts())
