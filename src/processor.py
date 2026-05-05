import pandas as pd
from src.validator import validate_return
from src.utils import calculate_days
from src.logger import logger

RETURN_WINDOW_DAYS = 7


def process_returns(orders_df: pd.DataFrame, returns_df: pd.DataFrame) -> pd.DataFrame:
    results = []

    for _, r in returns_df.iterrows():
        logger.info(f"Processing order {r['order_id']}")

        status, reason = validate_return(r, orders_df)

        # REJECTED path (covered by your tests)
        if status == "REJECTED":
            results.append({
                "order_id": r["order_id"],
                "status": "REJECTED",
                "refund": 0,
                "note": reason
            })
            continue

        # fetch order
        order = orders_df[orders_df["order_id"] == r["order_id"]].iloc[0]

        # calculate days (safe because validator already checks date)
        days = calculate_days(order["order_date"], r["return_date"])

        # BUSINESS RULES (ALL covered by your tests)
        if r["reason"] == "DAMAGED":
            status = "APPROVED"
            refund = order["amount"]

        elif days <= RETURN_WINDOW_DAYS:
            status = "APPROVED"
            refund = order["amount"]

        else:
            status = "LATE"
            refund = 0

        results.append({
            "order_id": r["order_id"],
            "status": status,
            "refund": refund,
            "note": ""
        })

    return pd.DataFrame(results)
