import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns


#Load dataset - Healthhcare dataset
data = pd.read_csv(r"C:\Users\saini\Downloads\archive (5)\healthcare_dataset.csv")


# EDA  (Exploratory Data Analysis)
print(data.head(3))
print(data.info())
print(data.describe())


# Total number of patients
total_patients = data["Name"].value_counts().sum()
print(f"Total_patients: {total_patients}")


# Distributiions of age into age groups  - using switch case

data["Age_Group"]= data["Age"].apply(lambda x: "Child" if x < 18 else ("Adult" if x < 65 else "Senior"))
print(data["Age_Group"].value_counts())

# sum of the billing amount 

total_amount = data["Billing Amount"].sum()
print(f"Total Billing Amount: {total_amount}")

# Average billing amount per patient
average_billing = data.groupby("Name")["Billing Amount"].mean()
print(average_billing)

# Visualizations

# Age distribution by patients
plt.figure(figsize=(10, 6))
plt.bar(data["Age_Group"].value_counts().index, data["Age_Group"].value_counts().values  )  # index for the age groups and values for the counts
plt.title("Age Distribution of Patients")
plt.xlabel("Age Group")
plt.ylabel("Number of Patients")
plt.savefig("age_distribution.png")  # Save the figure as a PNG file
plt.show()


# Revenue by Admission Type
plt.figure(figsize=(10, 6))
sns.barplot(x="Admission Type", y="Billing Amount", data=data, palette=["skyblue", "orange", "purple"])
plt.title("Revenue by Admission Type")
plt.xlabel("Admission Type")
plt.ylabel("Average Billing Amount")
plt.savefig("revenue_by_admission_type.png")  # Save the figure as a PNG file
plt.show()

# Revenue by Gender
plt.figure(figsize=(10, 6))
plt.pie(data["Billing Amount"].groupby(data["Gender"]).sum(), labels=data["Gender"].unique(), autopct="%1.1f%%", colors=["lightblue", "lightpink"], explode=[0.1, 0] , startangle=90)
plt.title("Revenue by Gender")
plt.savefig("revenue_by_gender.png")  # Save the figure as a PNG file
plt.show()


# Revenue by Age Group -  kde plot
plt.figure(figsize=(10,6))
sns.kdeplot(data=data, x="Billing Amount", hue="Age_Group", fill=True)
plt.title("Billing Distribution by Age Group")
plt.xlabel("Billing Amount")
plt.ylabel("Density")
plt.savefig("billing_distribution_by_age_group.png")  # Save the figure as a PNG file
plt.show()


# Correlation between age and billing amount
plt.figure(figsize=(10,6))
sns.scatterplot(x="Age", y="Billing Amount", data=data, hue="Gender", palette=["lightblue", "lightpink"])
plt.title("Correlation between Age and Billing Amount")
plt.xlabel("Age")
plt.ylabel("Billing Amount")
plt.savefig("correlation_age_billing.png")  # Save the figure as a PNG file
plt.show()

# Correlation heatmap 
plt.figure(figsize=(10,6))
sns.heatmap(data[["Age", "Billing Amount"]].corr(), annot=True,cmap="coolwarm", vmin=-1, vmax=1)       
plt.title("Correlation Heatmap")
plt.savefig("correlation_heatmap.png")  # Save the figure as a PNG file
plt.show()


# Line plot of  revune by time

plt.figure(figsize=(10,6))
data[" Date  of Admission"] = pd.to_datetime(data["Date of Admission"])
data["Month"] = data[" Date  of Admission"].dt.to_period("M")
monthly_revenue = data.groupby("Month")["Billing Amount"].sum()
monthly_revenue.plot(kind="line", marker="o")
plt.title("Monthly Revenue Over Time")
plt.xlabel("Month")
plt.ylabel("Total Billing Amount")
plt.xticks(rotation=45)
plt.savefig("monthly_revenue_over_time.png")  # Save the figure as a PNG file   
plt.show()  
