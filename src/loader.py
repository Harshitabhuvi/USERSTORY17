import pandas as pd

def load_data(orders_path: str, returns_path: str):
    orders = pd.read_csv(orders_path)
    returns = pd.read_csv(returns_path)

    # basic sanity: expected columns
    expected_orders = {"order_id", "order_date", "amount"}
    expected_returns = {"order_id", "return_date", "reason"}

    if not expected_orders.issubset(set(orders.columns)):
        raise ValueError(f"orders.csv missing columns: {expected_orders - set(orders.columns)}")

    if not expected_returns.issubset(set(returns.columns)):
        raise ValueError(f"returns.csv missing columns: {expected_returns - set(returns.columns)}")

    return orders, returns