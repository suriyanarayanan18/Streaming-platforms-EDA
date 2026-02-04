"""Run the core data pipeline (no plots) and export outputs.

Usage:
    python -m src.run
"""

from pathlib import Path
from datetime import datetime

import pandas as pd


def project_root() -> Path:
    root = Path.cwd()
    if root.name == "src":
        root = root.parent
    return root


def main() -> None:
    root = project_root()
    data_dir = root / "data"
    out_dir = root / "outputs"
    out_dir.mkdir(parents=True, exist_ok=True)

    amazon_csv = data_dir / "amazon_prime_users.csv"
    netflix_csv = data_dir / "Netflix Userbase.csv"

    if not amazon_csv.exists() or not netflix_csv.exists():
        raise FileNotFoundError(
            "Missing input files. Put 'amazon_prime_users.csv' and 'Netflix Userbase.csv' inside ./data/"
        )

    dfA = pd.read_csv(amazon_csv)
    dfN = pd.read_csv(netflix_csv)

    # Clean Amazon
    dfA["Date of Birth"] = pd.to_datetime(dfA["Date of Birth"], errors="coerce")
    dfA["Membership Start Date"] = pd.to_datetime(dfA["Membership Start Date"], errors="coerce")
    dfA["Membership End Date"] = pd.to_datetime(dfA["Membership End Date"], errors="coerce")
    dfA = dfA.drop_duplicates()

    # Age for Amazon
    today = datetime.today()
    dfA["Age"] = dfA["Date of Birth"].apply(
        lambda dob: today.year - dob.year - ((today.month, today.day) < (dob.month, dob.day))
        if pd.notna(dob)
        else pd.NA
    )

    # Clean Netflix
    dfN = dfN.copy()
    if "Device" in dfN.columns and "Devices Used" not in dfN.columns:
        dfN.rename(columns={"Device": "Devices Used"}, inplace=True)

    usa_data = dfN[dfN.get("Country") == "United States"].copy()

    monthly_plan_dfA = dfA[dfA.get("Subscription Plan") == "Monthly"].copy()

    # Merge (requires Age/Gender/Devices Used present in both)
    merged_data = pd.merge(
        usa_data, monthly_plan_dfA, on=["Gender", "Age", "Devices Used"], how="inner"
    )

    # Exports (same as notebook)
    device_counts = merged_data["Devices Used"].value_counts()
    age_summary = merged_data.groupby("Devices Used")["Age"].describe()
    age_summary["User Count"] = device_counts
    age_summary.to_csv(out_dir / "age_distribution_by_device.csv")

    gender_device_distribution = usa_data.groupby(["Devices Used", "Gender"]).size().unstack()
    gender_device_distribution = gender_device_distribution.reset_index()
    gender_device_distribution.to_csv(out_dir / "devicegender_summary.csv", index=False, header=True)

    subscription_summary = usa_data["Subscription Type"].value_counts().reset_index()
    subscription_summary.columns = ["Subscription Type", "Count"]
    subscription_summary.to_csv(out_dir / "subscription_summary.csv", index=False)

    subscription_summary_amazon = dfA["Subscription Plan"].value_counts().reset_index()
    subscription_summary_amazon.columns = ["Subscription Plan", "Count"]
    subscription_summary_amazon.to_csv(out_dir / "subscription_summary_amazon.csv", index=False)

    # Cleaned datasets
    dfA.to_csv(out_dir / "amazon_prime_users_cleaned.csv", index=False)
    usa_data.to_csv(out_dir / "netflix_users_usa_cleaned.csv", index=False)

    print("Done. Outputs written to:", out_dir)


if __name__ == "__main__":
    main()
