import pandas as pd

def validate_return(row, orders_df):
    # 1) invalid order_id
    if row["order_id"] not in set(orders_df["order_id"]):
        return "REJECTED", "Invalid order_id"

    # 2) invalid return_date
    try:
        pd.to_datetime(row["return_date"])
    except Exception:
        return "REJECTED", "Invalid date"

    return "VALID", ""