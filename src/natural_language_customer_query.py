import pandas as pd
from pathlib import Path


BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data" / "processed"
REPORT_DIR = BASE_DIR / "reports"


class NaturalLanguageCustomerQuery:

    def __init__(self):
        self.customers = self.load_data()

    def load_data(self):

        file_path = DATA_DIR / "enriched_customers.csv"

        if not file_path.exists():
            raise FileNotFoundError(
                "Customer dataset not found!"
            )

        df = pd.read_csv(file_path)

        # Load churn risk information
        risk_file = REPORT_DIR / "churn_risk_analysis.csv"

        if risk_file.exists():
            risk = pd.read_csv(risk_file)

            if "customer_id" in risk.columns:
                columns = [
                    col for col in risk.columns
                    if col == "customer_id"
                    or col not in df.columns
                ]

                df = df.merge(
                    risk[columns],
                    on="customer_id",
                    how="left"
                )

        # Load customer segmentation
        segment_file = DATA_DIR / "segmented_customers.csv"

        if segment_file.exists():
            segments = pd.read_csv(segment_file)

            if "customer_id" in segments.columns:
                columns = [
                    col for col in segments.columns
                    if col == "customer_id"
                    or col not in df.columns
                ]

                df = df.merge(
                    segments[columns],
                    on="customer_id",
                    how="left"
                )

        return df

    def process_query(self, question):

        question = question.lower().strip()
        df = self.customers

        # Total customers
        if "total customer" in question or "how many customer" in question:
            return f"Total customers: {len(df)}"

        # Active customers
        if "active customer" in question:
            count = int((df["churn"] == 0).sum())
            return f"Active customers: {count}"

        # Churned customers
        if "churned customer" in question:
            count = int((df["churn"] == 1).sum())
            return f"Churned customers: {count}"

        # Total revenue
        if "total revenue" in question or "monthly revenue" in question:
            total = df["monthly_spend"].sum()
            return f"Total monthly revenue: Rs. {total:,.2f}"

        # Average spending
        if "average spend" in question or "average spending" in question:
            average = df["monthly_spend"].mean()
            return f"Average monthly spending: Rs. {average:,.2f}"

        # Highest spender
        if "highest spender" in question or "top spender" in question:
            customer = df.loc[df["monthly_spend"].idxmax()]
            return (
                f"Highest spender: {customer['name']} "
                f"({customer['customer_id']}) - "
                f"Rs. {customer['monthly_spend']:,.2f}"
            )

        # Highest risk customers
        if "high risk" in question:
            if "churn_risk" not in df.columns:
                return "Churn risk information unavailable."

            high_risk = df[
                df["churn_risk"].astype(str).str.lower() == "high risk"
            ]

            if high_risk.empty:
                return "No high-risk customers found."

            return (
                "High-risk customers:\n"
                + high_risk[
                    ["customer_id", "name", "churn_risk"]
                ].to_string(index=False)
            )

        # Plan-based query
        for plan in ["basic", "premium", "standard"]:

            if plan in question and "plan" in df.columns:

                plan_data = df[
                    df["plan"].astype(str).str.lower() == plan
                ]

                if plan_data.empty:
                    return f"No customers found in {plan} plan."

                return (
                    f"{plan.title()} Plan Analysis:\n"
                    f"Total customers: {len(plan_data)}\n"
                    f"Average spending: Rs. "
                    f"{plan_data['monthly_spend'].mean():,.2f}\n"
                    f"Total revenue: Rs. "
                    f"{plan_data['monthly_spend'].sum():,.2f}"
                )

        # Individual customer search
        for _, customer in df.iterrows():

            name = str(customer["name"]).lower()
            customer_id = str(customer["customer_id"]).lower()

            if name in question or customer_id in question:

                return (
                    "\nCUSTOMER DETAILS\n"
                    "-------------------------\n"
                    f"Name: {customer['name']}\n"
                    f"Customer ID: {customer['customer_id']}\n"
                    f"Age: {customer['age']}\n"
                    f"City: {customer['city']}\n"
                    f"Plan: {customer['plan']}\n"
                    f"Monthly Spend: Rs. {customer['monthly_spend']}\n"
                    f"Tenure: {customer['tenure_months']} months\n"
                    f"Churn Risk: {customer.get('churn_risk', 'N/A')}"
                )

        return (
            "Sorry, I couldn't understand your question.\n"
            "Please try another customer-related question."
        )

    def run(self):

        print("\n======================================")
        print(" NATURAL LANGUAGE CUSTOMER QUERY")
        print("======================================")

        print("\nAsk questions about your customers.")
        print("Type 'exit' to stop.")

        while True:

            question = input("\nYou: ")

            if question.lower().strip() == "exit":
                print("Assistant: Thank you!")
                break

            answer = self.process_query(question)

            print("\nAssistant:", answer)


if __name__ == "__main__":

    assistant = NaturalLanguageCustomerQuery()
    assistant.run()