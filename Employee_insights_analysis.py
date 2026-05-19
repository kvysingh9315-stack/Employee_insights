import pandas as pd
import sqlite3

conn=sqlite3.connect("Employee_data_project.db")


d=pd.read_csv("Employee_data_project.csv")
d.columns = d.columns.str.strip()

Total_employees=d.shape[0]
print("Total number of employees:",Total_employees)

Gender_count=d['Gender'].value_counts()
print("Gender",Gender_count)

High_salary=d[d["Salary"]>=50000]
print("High salary employees are:",High_salary)

lowest_salary=d[d["Salary"]==d["Salary"].min()]
print("Lowest salary employees are :",lowest_salary)

avg_salary=d["Salary"].mean()
print("Average salary of the employee is ;",avg_salary)

avg_role_salary=d.groupby("Role")["Salary"].mean()
print("Average salary by every role :",avg_role_salary)

risk_employee=d[(d["Performance_Score"]<=75) & (d["Salary"]>avg_salary)]
print("Employees at risk of fired :",risk_employee)


def promotion(df):
    avg = df["Salary"].mean()
    condition = (df["Salary"] < avg) & (df["Performance_Score"] > 80)

    df.loc[condition, "Salary"] = (df.loc[condition, "Salary"] * 1.10).round().astype(int)

    promoted_names = df.loc[condition, "Name"]

    return df,promoted_names
d,promoted = promotion(d)


print("Employees who got promoted are:",promoted)
print("Updated data:\n",d)

d.to_sql("employees", conn, if_exists="replace", index=False)
print("\nData pushed to SQLite DB successfully!")
conn.close()

d.to_excel("Employees_sheet.xlsx", index=False)

