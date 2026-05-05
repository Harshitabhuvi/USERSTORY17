# 📦 E-commerce Returns Processing & Dashboard

An end-to-end data processing project that analyzes e-commerce return requests, applies business rules, and visualizes insights using an interactive Streamlit dashboard.

---

## 🚀 Features

### Backend (Data Processing)

* Load and validate CSV data
* Apply return policies:

  * Full refund within 7 days
  * Damaged items → full refund
  * Late returns → no refund
  * Invalid orders/dates → rejected
* Generate:

  * Refund report (CSV)
  * Summary insights (JSON)

---

### Dashboard (Streamlit)

* Upload Orders & Returns CSV files
* Real-time processing
* Key metrics:

  * Total returns
  * Approved / Rejected / Late
  * Total refund amount
  * Approval rate
* Visualizations:

  * Bar chart (status distribution)
  * Pie chart (return breakdown)
* Filterable data table
* Download processed report

---

## 🧱 Project Structure

ecommerce_returns/
│
├── data/
│   ├── orders_final.csv
│   └── returns_final.csv
│
├── output/
│   ├── refund_report.csv
│   └── return_summary.json
│
├── src/
│   ├── loader.py
│   ├── processor.py
│   ├── validator.py
│   ├── utils.py
│   └── logger.py
│
├── tests/
│   └── test_returns.py
│
├── app.py
├── main.py
├── requirements.txt
└── README.md

---

## ⚙️ Installation

git clone <your-repo-link>
cd ecommerce_returns
pip install -r requirements.txt

---

## ▶️ Run Backend

python main.py

---

## 🧪 Run Tests

python -m unittest discover -s tests

---

## 📊 Run Dashboard

streamlit run app.py

Open in browser:
http://localhost:8501

---

## 📄 Input Format

### Orders CSV

order_id,customer_id,product_id,quantity,amount,order_date
O001,C001,P001,2,2000,2024-12-01

---

### Returns CSV

order_id,return_date,reason
O001,2024-12-05,NORMAL

---

## 🧠 Business Rules

* Return within 7 days → Full refund
* Damaged items → Full refund
* Late return (>7 days) → No refund
* Invalid order_id → Rejected
* Invalid date → Rejected

---

## 📈 Example Output

order_id | status   | refund | note
O001     | APPROVED | 2000   |
O002     | LATE     | 0      |
O010     | REJECTED | 0      | Invalid order_id

---

## 📌 Tech Stack

Python
Pandas
Streamlit
Plotly
Unittest
Coverage

---

## 🎯 Highlights

* Modular architecture
* Clean validation logic
* High test coverage (~90%+)
* Interactive dashboard
* Real-world business rules

---

## 💬 Project Explanation

Built an end-to-end return processing system with validation, business rule engine, and an interactive dashboard using Streamlit and Plotly.

---

## 🚀 Future Improvements

* Add database (PostgreSQL / SQLite)
* Build API (FastAPI)
* Deploy online (Streamlit Cloud / AWS)
* Add advanced analytics

-----


