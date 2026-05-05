import json
from pathlib import Path
from datetime import datetime

from src.loader import load_data
from src.processor import process_returns

DATA_DIR = Path("data")
OUTPUT_DIR = Path("output")

ORDERS_FILE = DATA_DIR / "orders_final.csv"
RETURNS_FILE = DATA_DIR / "returns_final.csv"


def main():
    orders, returns = load_data(ORDERS_FILE, RETURNS_FILE)

    result_df = process_returns(orders, returns)

    OUTPUT_DIR.mkdir(exist_ok=True)

    # 1) CSV report
    csv_path = OUTPUT_DIR / "refund_report.csv"
    result_df.to_csv(csv_path, index=False)

    # 2) JSON summary
    summary = {
        "total_records": len(result_df),
        "approved": int((result_df["status"] == "APPROVED").sum()),
        "rejected": int((result_df["status"] == "REJECTED").sum()),
        "late": int((result_df["status"] == "LATE").sum()),
        "total_refund": float(result_df["refund"].sum()),
        "approval_rate": round(
            (result_df["status"] == "APPROVED").sum() / len(result_df) * 100, 2
        )
    }

    # rejection breakdown
    summary["rejection_reasons"] = (
        result_df[result_df["status"] == "REJECTED"]["note"]
        .value_counts()
        .to_dict()
    )

    # status distribution
    summary["status_distribution"] = (
        result_df["status"].value_counts().to_dict()
    )

    # timestamp
    summary["generated_at"] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    # save JSON
    json_path = OUTPUT_DIR / "return_summary.json"
    with open(json_path, "w") as f:
        json.dump(summary, f, indent=4)

    print("✅ Done!")
    print(f"CSV  -> {csv_path}")
    print(f"JSON -> {json_path}")


if __name__ == "__main__":
    main()