import pandas as pd
from pathlib import Path
from datetime import datetime


# Project paths
BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data" / "processed"
REPORT_DIR = BASE_DIR / "reports"

REPORT_DIR.mkdir(parents=True, exist_ok=True)


class AICustomerInsightsGenerator:

    def __init__(self):
        self.customers = self.load_customer_data()

    def load_customer_data(self):
        """Load customer data and available analysis reports."""

        main_file = DATA_DIR / "enriched_customers.csv"

        if not main_file.exists():
            raise FileNotFoundError(
                "enriched_customers.csv not found!"
            )

        customers = pd.read_csv(main_file)

        # Load segmentation data
        segmentation_file = DATA_DIR / "segmented_customers.csv"

        if segmentation_file.exists():

            segmentation = pd.read_csv(segmentation_file)

            if "customer_id" in segmentation.columns:

                columns = [
                    col for col in segmentation.columns
                    if col == "customer_id"
                    or col not in customers.columns
                ]

                customers = customers.merge(
                    segmentation[columns],
                    on="customer_id",
                    how="left"
                )

        # Load churn risk analysis
        risk_file = REPORT_DIR / "churn_risk_analysis.csv"

        if risk_file.exists():

            risk = pd.read_csv(risk_file)

            if "customer_id" in risk.columns:

                columns = [
                    col for col in risk.columns
                    if col == "customer_id"
                    or col not in customers.columns
                ]

                customers = customers.merge(
                    risk[columns],
                    on="customer_id",
                    how="left"
                )

        return customers

    def generate_insights(self):

        df = self.customers

        total_customers = len(df)

        active_customers = int(
            (df["churn"] == 0).sum()
        )

        churned_customers = int(
            (df["churn"] == 1).sum()
        )

        churn_rate = (
            churned_customers / total_customers * 100
            if total_customers > 0 else 0
        )

        total_revenue = df["monthly_spend"].sum()
        average_spend = df["monthly_spend"].mean()

        highest_spender = df.loc[
            df["monthly_spend"].idxmax()
        ]

        plan_summary = df.groupby("plan")[
            "monthly_spend"
        ].agg(["count", "mean", "sum"])

        insights = []

        insights.append("=" * 55)
        insights.append(
            "AI CUSTOMER INTELLIGENCE - BUSINESS INSIGHTS"
        )
        insights.append("=" * 55)

        insights.append(
            f"\nReport Date: "
            f"{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}"
        )

        # Customer overview
        insights.append("\n1. CUSTOMER OVERVIEW")
        insights.append("-" * 40)

        insights.append(
            f"Total Customers: {total_customers}"
        )

        insights.append(
            f"Active Customers: {active_customers}"
        )

        insights.append(
            f"Churned Customers: {churned_customers}"
        )

        insights.append(
            f"Churn Rate: {churn_rate:.2f}%"
        )

        # Revenue insights
        insights.append("\n2. REVENUE INSIGHTS")
        insights.append("-" * 40)

        insights.append(
            f"Total Monthly Revenue: Rs. {total_revenue:,.2f}"
        )

        insights.append(
            f"Average Monthly Spend: Rs. {average_spend:,.2f}"
        )

        insights.append(
            f"Highest Spender: {highest_spender['name']} "
            f"(Rs. {highest_spender['monthly_spend']:,.2f})"
        )

        # Plan performance
        insights.append("\n3. PLAN PERFORMANCE")
        insights.append("-" * 40)

        for plan, row in plan_summary.iterrows():

            insights.append(
                f"{plan}: Customers={int(row['count'])}, "
                f"Average Spend=Rs. {row['mean']:,.2f}, "
                f"Total Revenue=Rs. {row['sum']:,.2f}"
            )

        # Churn risk insights
        insights.append("\n4. CHURN RISK INSIGHTS")
        insights.append("-" * 40)

        if "churn_risk" in df.columns:

            risk_data = (
                df["churn_risk"]
                .fillna("Unknown")
                .astype(str)
                .str.strip()
                .str.lower()
            )

            high_count = int(
                (risk_data == "high risk").sum()
            )

            medium_count = int(
                (risk_data == "medium risk").sum()
            )

            low_count = int(
                (risk_data == "low risk").sum()
            )

            insights.append(
                f"High Risk Customers: {high_count}"
            )

            insights.append(
                f"Medium Risk Customers: {medium_count}"
            )

            insights.append(
                f"Low Risk Customers: {low_count}"
            )

        else:

            insights.append(
                "Churn risk details unavailable."
            )

            high_count = 0

        # Business recommendations
        insights.append("\n5. BUSINESS RECOMMENDATIONS")
        insights.append("-" * 40)

        if churn_rate > 20:

            insights.append(
                "1. Churn rate is high. "
                "Improve customer retention."
            )

        else:

            insights.append(
                "1. Continue existing customer "
                "retention strategies."
            )

        if high_count > 0:

            insights.append(
                f"2. Contact {high_count} high-risk customers "
                "with personalized retention offers."
            )

        else:

            insights.append(
                "2. Continue monitoring customer churn risk."
            )

        basic_customers = df[
            df["plan"].astype(str).str.lower() == "basic"
        ]

        if len(basic_customers) > 0:

            insights.append(
                "3. Offer suitable upgrades to Basic plan customers."
            )

        insights.append(
            "4. Reward loyal and high-value customers."
        )

        insights.append(
            "5. Monitor customer spending and engagement regularly."
        )

        insights.append("\n" + "=" * 55)
        insights.append("END OF CUSTOMER INSIGHTS REPORT")
        insights.append("=" * 55)

        return "\n".join(insights)

    def save_report(self, report):

        output_file = REPORT_DIR / "ai_customer_insights.txt"

        with open(
            output_file,
            "w",
            encoding="utf-8"
        ) as file:

            file.write(report)

        print(
            f"\nReport saved successfully: {output_file}"
        )

    def run(self):

        print("\nGenerating Customer Insights...")

        report = self.generate_insights()

        print(report)

        self.save_report(report)


if __name__ == "__main__":

    generator = AICustomerInsightsGenerator()
    generator.run()