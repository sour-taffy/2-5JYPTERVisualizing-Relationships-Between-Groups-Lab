import pandas as pd
import matplotlib.pyplot as plt
import seaborn as s
df = pd.read_csv('loan_data.csv', encoding='ISO-8859-1')


s.barplot(data=df, x="person_gender", y="loan_status")
plt.title("Approval Rate by Gender")
plt.ylabel("Approval Rate")
plt.show()

s.boxplot(data=df, x="loan_status", y="person_age")
plt.title("Age by Loan status")
plt.xlabel("Loan Status")
plt.ylabel("Age")
plt.show()
s.boxplot(data=df, x="loan_status", y="person_income")
plt.title("Income by Loan status")
plt.xlabel("Loan Status")
plt.ylabel("Income")
plt.show()
s.boxplot(data=df, x="loan_status", y="person_emp_exp")
plt.title("Exp by Loan status")
plt.xlabel("Loan Status")
plt.ylabel("Exp")
plt.show()

s.boxplot(data=df, x="loan_status", y="loan_amnt")
plt.title("Amount by Loan status")
plt.xlabel("Loan Status")
plt.ylabel("Loan Amount")
plt.show()
s.boxplot(data=df, x="loan_status", y="loan_int_rate")
plt.title("Intrest Rate by Loan status")
plt.xlabel("Loan Status")
plt.ylabel("Loan Intrest")
plt.show()
s.boxplot(data=df, x="loan_status", y="credit_score")
plt.title("Credit Score by Loan status")
plt.xlabel("Loan Status")
plt.ylabel("Credit Score")
plt.show()

