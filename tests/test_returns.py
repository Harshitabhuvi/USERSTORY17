import unittest
import pandas as pd
from src.processor import process_returns

# import logging
# logging.disable(logging.CRITICAL)


class TestReturns(unittest.TestCase):

    def test_invalid_order_rejected(self):
        orders = pd.DataFrame([
            {"order_id": 1, "order_date": "2024-01-01", "amount": 100}
        ])
        returns = pd.DataFrame([
            {"order_id": 999, "return_date": "2024-01-02", "reason": "NORMAL"}
        ])

        result = process_returns(orders, returns)
        self.assertEqual(result.iloc[0]["status"], "REJECTED")


    def test_invalid_date_rejected(self):
        orders = pd.DataFrame([
            {"order_id": 1, "order_date": "2024-01-01", "amount": 100}
        ])
        returns = pd.DataFrame([
            {"order_id": 1, "return_date": "invalid-date", "reason": "NORMAL"}
        ])

        result = process_returns(orders, returns)
        self.assertEqual(result.iloc[0]["status"], "REJECTED")


    def test_full_refund_within_window(self):
        orders = pd.DataFrame([
            {"order_id": 1, "order_date": "2024-01-01", "amount": 100}
        ])
        returns = pd.DataFrame([
            {"order_id": 1, "return_date": "2024-01-05", "reason": "NORMAL"}
        ])

        result = process_returns(orders, returns)
        self.assertEqual(result.iloc[0]["refund"], 100)


    def test_late_return_no_refund(self):
        orders = pd.DataFrame([
            {"order_id": 1, "order_date": "2024-01-01", "amount": 100}
        ])
        returns = pd.DataFrame([
            {"order_id": 1, "return_date": "2024-01-20", "reason": "NORMAL"}
        ])

        result = process_returns(orders, returns)
        self.assertEqual(result.iloc[0]["status"], "LATE")


    def test_damaged_full_refund(self):
        orders = pd.DataFrame([
            {"order_id": 1, "order_date": "2024-01-01", "amount": 100}
        ])
        returns = pd.DataFrame([
            {"order_id": 1, "return_date": "2024-02-01", "reason": "DAMAGED"}
        ])

        result = process_returns(orders, returns)
        self.assertEqual(result.iloc[0]["refund"], 100)


    def test_refund_calculation(self):
        orders = pd.DataFrame([
            {"order_id": 1, "order_date": "2024-01-01", "amount": 500}
        ])

        returns = pd.DataFrame([
            {"order_id": 1, "return_date": "2024-01-03", "reason": "NORMAL"}
        ])

        result = process_returns(orders, returns)
        self.assertEqual(result.iloc[0]["refund"], 500)


    # ✅ ONLY NEW TEST (for loader coverage)
    def test_load_data(self):
        from src.loader import load_data
        import os

        orders = pd.DataFrame([
            {"order_id": 1, "order_date": "2024-01-01", "amount": 100}
        ])
        returns = pd.DataFrame([
            {"order_id": 1, "return_date": "2024-01-02", "reason": "NORMAL"}
        ])

        orders.to_csv("temp_orders.csv", index=False)
        returns.to_csv("temp_returns.csv", index=False)

        o, r = load_data("temp_orders.csv", "temp_returns.csv")

        self.assertEqual(len(o), 1)
        self.assertEqual(len(r), 1)

        # cleanup
        os.remove("temp_orders.csv")
        os.remove("temp_returns.csv")


if __name__ == "__main__":
    unittest.main()