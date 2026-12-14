import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_PATH = BASE_DIR / "data" / "processed" / "cleaned_customers.csv"
OUTPUT_DIR = BASE_DIR / "reports"

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

df = pd.read_csv(DATA_PATH)

# Chart 1: Customer distribution by city
df["city"].value_counts().plot(kind="bar")
plt.title("Customers by City")
plt.xlabel("City")
plt.ylabel("Number of Customers")
plt.tight_layout()
plt.savefig(OUTPUT_DIR / "customers_by_city.png")
plt.close()

# Chart 2: Customer distribution by plan
df["plan"].value_counts().plot(kind="pie", autopct="%1.1f%%")
plt.title("Customer Plan Distribution")
plt.ylabel("")
plt.tight_layout()
plt.savefig(OUTPUT_DIR / "plan_distribution.png")
plt.close()

# Chart 3: Monthly spending distribution
df["monthly_spend"].plot(kind="hist", bins=5)
plt.title("Monthly Spending Distribution")
plt.xlabel("Monthly Spend")
plt.ylabel("Frequency")
plt.tight_layout()
plt.savefig(OUTPUT_DIR / "monthly_spending.png")
plt.close()

# Chart 4: Churn distribution
df["churn"].value_counts().plot(kind="bar")
plt.title("Customer Churn Distribution")
plt.xlabel("Churn (0 = Active, 1 = Churned)")
plt.ylabel("Number of Customers")
plt.tight_layout()
plt.savefig(OUTPUT_DIR / "churn_distribution.png")
plt.close()

# Chart 5: Average spending by plan
df.groupby("plan")["monthly_spend"].mean().plot(kind="bar")
plt.title("Average Monthly Spending by Plan")
plt.xlabel("Plan")
plt.ylabel("Average Monthly Spend")
plt.tight_layout()
plt.savefig(OUTPUT_DIR / "spending_by_plan.png")
plt.close()

print("ALL 5 EDA CHARTS CREATED SUCCESSFULLY!")
print("Charts saved inside reports folder.")