import pandas as pd
from pathlib import Path


# Project paths
BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data" / "processed"
REPORT_DIR = BASE_DIR / "reports"


class CustomerIntelligenceAssistant:

    def __init__(self):
        self.customers = self.load_data()
        print("\nCustomer Intelligence Assistant Ready!")

    def load_data(self):
        """Load customer datasets and merge available information."""

        file_names = [
            DATA_DIR / "enriched_customers.csv",
            DATA_DIR / "segmented_customers.csv",
            REPORT_DIR / "churn_risk_analysis.csv",
            REPORT_DIR / "customer_lifetime_value.csv"
        ]

        dataframes = []

        for file_path in file_names:
            if file_path.exists():
                df = pd.read_csv(file_path)

                if "customer_id" in df.columns:
                    dataframes.append(df)

        if not dataframes:
            raise FileNotFoundError(
                "Customer CSV files not found. "
                "Please check data/processed and reports folders."
            )

        customers = dataframes[0]

        for df in dataframes[1:]:
            new_columns = [
                col for col in df.columns
                if col == "customer_id"
                or col not in customers.columns
            ]

            customers = customers.merge(
                df[new_columns],
                on="customer_id",
                how="left"
            )

        return customers

    def answer(self, question):
        """Understand a simple customer question and return an answer."""

        question = question.lower().strip()
        df = self.customers

        # Total customers
        if "total customer" in question or "how many customer" in question:
            return f"Total customers: {len(df)}"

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

        # Churn information
        if "churn rate" in question:
            if "churn" in df.columns:
                rate = df["churn"].mean() * 100
                return f"Customer churn rate: {rate:.2f}%"

        if "churned customer" in question:
            if "churn" in df.columns:
                count = int((df["churn"] == 1).sum())
                return f"Total churned customers: {count}"

        # High-risk customers
        if "high risk" in question:
            if "risk_level" in df.columns:
                high_risk = df[
                    df["risk_level"].astype(str).str.lower() == "high"
                ]

                if high_risk.empty:
                    return "No high-risk customers found."

                return (
                    "High-risk customers:\n"
                    + high_risk[
                        ["customer_id", "name", "risk_level"]
                    ].to_string(index=False)
                )

            return "Churn risk information is not available."

        # Customer lookup by name or ID
        for _, customer in df.iterrows():
            name = str(customer.get("name", "")).lower()
            customer_id = str(customer.get("customer_id", "")).lower()

            if name and name in question:
                return self.customer_details(customer)

            if customer_id and customer_id in question:
                return self.customer_details(customer)

        # Plan information
        if "premium" in question or "basic" in question or "standard" in question:
            plan_name = next(
                (plan for plan in ["premium", "basic", "standard"]
                 if plan in question),
                None
            )

            if plan_name and "plan" in df.columns:
                plan_data = df[
                    df["plan"].astype(str).str.lower() == plan_name
                ]

                if plan_data.empty:
                    return f"No customers found in {plan_name} plan."

                return (
                    f"{plan_name.title()} Plan:\n"
                    f"Customers: {len(plan_data)}\n"
                    f"Average spending: Rs. "
                    f"{plan_data['monthly_spend'].mean():,.2f}"
                )

        return (
            "Sorry, I couldn't understand that question.\n"
            "Try asking about total customers, revenue, "
            "churn rate, high-risk customers or a customer name."
        )

    def customer_details(self, customer):
        """Display individual customer information."""

        details = [
            f"Customer Name: {customer.get('name', 'N/A')}",
            f"Customer ID: {customer.get('customer_id', 'N/A')}",
            f"Plan: {customer.get('plan', 'N/A')}",
            f"Monthly Spend: Rs. {customer.get('monthly_spend', 'N/A')}",
            f"Tenure: {customer.get('tenure_months', 'N/A')} months",
            f"Customer Segment: {customer.get('customer_segment', 'N/A')}",
            f"Churn Risk: {customer.get('risk_level', 'N/A')}"
        ]

        return "\n".join(details)


def main():

    assistant = CustomerIntelligenceAssistant()

    print("\n===================================")
    print(" ENTERPRISE CUSTOMER AI ASSISTANT")
    print("===================================")
    print("Ask questions about your customers.")
    print("Type 'exit' to stop.")

    while True:

        question = input("\nYou: ")

        if question.lower().strip() == "exit":
            print("Assistant: Thank you!")
            break

        response = assistant.answer(question)

        print("\nAssistant:", response)


if __name__ == "__main__":
    main()