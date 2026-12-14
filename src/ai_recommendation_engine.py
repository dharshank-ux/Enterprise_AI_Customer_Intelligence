import pandas as pd
from pathlib import Path


BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data" / "processed"
REPORT_DIR = BASE_DIR / "reports"

REPORT_DIR.mkdir(parents=True, exist_ok=True)


class AIRecommendationEngine:

    def __init__(self):
        self.customers = self.load_customer_data()

    def load_customer_data(self):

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

        return df

    def generate_recommendation(self, customer):

        recommendations = []

        plan = str(customer["plan"]).lower()

        spend = float(customer["monthly_spend"])

        churn_risk = str(
            customer.get("churn_risk", "Unknown")
        ).lower()

        tenure = int(customer["tenure_months"])

        # High churn risk
        if churn_risk == "high risk":

            recommendations.append(
                "High Priority: Provide personalized "
                "retention offers and discounts."
            )

        elif churn_risk == "medium risk":

            recommendations.append(
                "Medium Priority: Improve engagement "
                "through targeted campaigns."
            )

        else:

            recommendations.append(
                "Maintain customer satisfaction "
                "through regular engagement."
            )

        # Plan-based recommendations
        if plan == "basic":

            recommendations.append(
                "Suggest upgrading from Basic to Standard "
                "plan with suitable benefits."
            )

        elif plan == "standard":

            recommendations.append(
                "Promote Premium plan features "
                "to increase customer value."
            )

        elif plan == "premium":

            recommendations.append(
                "Offer loyalty rewards and exclusive benefits."
            )

        # Spending-based recommendations
        if spend < 1000:

            recommendations.append(
                "Provide affordable offers to increase "
                "customer spending."
            )

        elif spend >= 2500:

            recommendations.append(
                "Recognize this high-value customer "
                "with special rewards."
            )

        # Tenure-based recommendations
        if tenure >= 18:

            recommendations.append(
                "Reward long-term loyalty with "
                "special membership benefits."
            )

        else:

            recommendations.append(
                "Improve onboarding and customer engagement."
            )

        return recommendations

    def generate_all_recommendations(self):

        results = []

        for _, customer in self.customers.iterrows():

            recommendations = self.generate_recommendation(
                customer
            )

            for recommendation in recommendations:

                results.append({
                    "customer_id": customer["customer_id"],
                    "name": customer["name"],
                    "plan": customer["plan"],
                    "monthly_spend": customer["monthly_spend"],
                    "churn_risk": customer.get(
                        "churn_risk", "Unknown"
                    ),
                    "recommendation": recommendation
                })

        return pd.DataFrame(results)

    def save_recommendations(self, recommendations):

        output_file = (
            REPORT_DIR / "customer_recommendations.csv"
        )

        recommendations.to_csv(
            output_file,
            index=False
        )

        print(
            f"\nRecommendations saved successfully: {output_file}"
        )

    def run(self):

        print("\n==========================================")
        print(" AI CUSTOMER RECOMMENDATION ENGINE")
        print("==========================================")

        recommendations = self.generate_all_recommendations()

        print("\nCUSTOMER RECOMMENDATIONS")
        print("------------------------------------------")

        for customer_id, group in recommendations.groupby(
            "customer_id",
            sort=False
        ):

            customer_name = group.iloc[0]["name"]

            print(
                f"\nCustomer: {customer_name} ({customer_id})"
            )

            for recommendation in group["recommendation"]:

                print(f"- {recommendation}")

        self.save_recommendations(recommendations)


if __name__ == "__main__":

    engine = AIRecommendationEngine()
    engine.run()