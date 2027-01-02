import pandas as pd
from pathlib import Path

# Load recommendation dataset
BASE_DIR = Path(__file__).resolve().parent.parent
DATA_PATH = BASE_DIR / "reports" / "fund_recommendations.csv"

recommendations = pd.read_csv(DATA_PATH)


def recommend_funds(risk_appetite):
    risk_appetite = risk_appetite.title()

    result = recommendations[
        recommendations["risk_appetite"] == risk_appetite
    ]

    result = result.sort_values(
        by="average_sharpe",
        ascending=False
    )

    return result.head(3)


if __name__ == "__main__":
    for risk in ["Low", "Moderate", "High"]:
        print(f"\nTop 3 funds for {risk} risk:")
        print(recommend_funds(risk).to_string(index=False))