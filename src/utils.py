from datetime import datetime

DATE_FORMATS = ("%Y-%m-%d", "%d-%m-%Y")


def parse_date_safe(date_str: str):
    for fmt in DATE_FORMATS:
        try:
            return datetime.strptime(date_str, fmt)
        except ValueError:
            continue
    raise ValueError(f"Invalid date format: {date_str}")


def calculate_days(order_date: str, return_date: str) -> int:
    o = parse_date_safe(order_date)
    r = parse_date_safe(return_date)
    return (r - o).days