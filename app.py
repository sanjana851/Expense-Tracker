import csv
import os
import calendar
from datetime import date
import pandas as pd
import streamlit as st

st.set_page_config(page_title="FinLedger — Expense Tracker", page_icon="💰", layout="wide")

CSV_FILE = "expenses.csv"
CATEGORIES = ["Food", "Transport", "Utilities", "Entertainment", "Shopping", "Health", "Education", "Other"]

SAMPLE_EXPENSES = [
    # October 2026 (15 entries)
    {"date": "2026-10-01", "category": "Food", "amount": 450.0, "note": "Monthly grocery run"},
    {"date": "2026-10-03", "category": "Transport", "amount": 120.0, "note": "Metro pass"},
    {"date": "2026-10-05", "category": "Utilities", "amount": 1350.0, "note": "Electricity bill"},
    {"date": "2026-10-07", "category": "Food", "amount": 280.0, "note": "Lunch with friends"},
    {"date": "2026-10-09", "category": "Shopping", "amount": 950.0, "note": "Study backpack"},
    {"date": "2026-10-11", "category": "Entertainment", "amount": 350.0, "note": "Movie tickets"},
    {"date": "2026-10-13", "category": "Health", "amount": 400.0, "note": "Pharmacy vitamins"},
    {"date": "2026-10-15", "category": "Education", "amount": 600.0, "note": "Python reference book"},
    {"date": "2026-10-17", "category": "Transport", "amount": 180.0, "note": "Auto rickshaw rides"},
    {"date": "2026-10-19", "category": "Food", "amount": 320.0, "note": "Vegetables & fruits"},
    {"date": "2026-10-21", "category": "Utilities", "amount": 499.0, "note": "Mobile & internet recharge"},
    {"date": "2026-10-23", "category": "Shopping", "amount": 720.0, "note": "Casual wear"},
    {"date": "2026-10-25", "category": "Entertainment", "amount": 299.0, "note": "Streaming subscription"},
    {"date": "2026-10-28", "category": "Food", "amount": 510.0, "note": "Weekend dinner"},
    {"date": "2026-10-30", "category": "Other", "amount": 200.0, "note": "Stationery & printouts"},
    # November 2026 (15 entries)
    {"date": "2026-11-01", "category": "Food", "amount": 520.0, "note": "Groceries"},
    {"date": "2026-11-03", "category": "Utilities", "amount": 1410.0, "note": "Electricity bill"},
    {"date": "2026-11-04", "category": "Transport", "amount": 150.0, "note": "Bus pass"},
    {"date": "2026-11-06", "category": "Shopping", "amount": 1200.0, "note": "Festive clothes"},
    {"date": "2026-11-08", "category": "Food", "amount": 340.0, "note": "Bakery & snacks"},
    {"date": "2026-11-10", "category": "Entertainment", "amount": 420.0, "note": "Concert / event"},
    {"date": "2026-11-12", "category": "Education", "amount": 450.0, "note": "Online course fee"},
    {"date": "2026-11-14", "category": "Health", "amount": 250.0, "note": "Dental checkup"},
    {"date": "2026-11-16", "category": "Transport", "amount": 210.0, "note": "Cab ride"},
    {"date": "2026-11-18", "category": "Food", "amount": 390.0, "note": "Fresh produce"},
    {"date": "2026-11-20", "category": "Utilities", "amount": 499.0, "note": "Internet bill"},
    {"date": "2026-11-22", "category": "Shopping", "amount": 640.0, "note": "Headphones"},
    {"date": "2026-11-25", "category": "Entertainment", "amount": 299.0, "note": "Streaming renewal"},
    {"date": "2026-11-27", "category": "Food", "amount": 480.0, "note": "Dinner out"},
    {"date": "2026-11-29", "category": "Other", "amount": 175.0, "note": "Notebook & pens"},
    # December 2026 (15 entries)
    {"date": "2026-12-01", "category": "Food", "amount": 490.0, "note": "Monthly pantry stock"},
    {"date": "2026-12-02", "category": "Utilities", "amount": 1340.0, "note": "Electricity bill"},
    {"date": "2026-12-04", "category": "Transport", "amount": 160.0, "note": "City travel"},
    {"date": "2026-12-06", "category": "Education", "amount": 550.0, "note": "Project printing & binding"},
    {"date": "2026-12-07", "category": "Food", "amount": 310.0, "note": "Cafe coffee & snacks"},
    {"date": "2026-12-08", "category": "Shopping", "amount": 890.0, "note": "Winter hoodie"},
    {"date": "2026-12-09", "category": "Health", "amount": 320.0, "note": "Checkup & meds"},
    {"date": "2026-12-10", "category": "Entertainment", "amount": 380.0, "note": "Weekend movie"},
    {"date": "2026-12-11", "category": "Transport", "amount": 220.0, "note": "Auto rides"},
    {"date": "2026-12-12", "category": "Food", "amount": 410.0, "note": "Supermarket items"},
    {"date": "2026-12-13", "category": "Utilities", "amount": 499.0, "note": "Mobile recharge"},
    {"date": "2026-12-14", "category": "Shopping", "amount": 540.0, "note": "Desk lamp"},
    {"date": "2026-12-15", "category": "Entertainment", "amount": 299.0, "note": "Streaming subscription"},
    {"date": "2026-12-16", "category": "Food", "amount": 600.0, "note": "Celebration dinner"},
    {"date": "2026-12-17", "category": "Other", "amount": 150.0, "note": "Gift wrap & card"},
]

def load_expenses():
    if not os.path.exists(CSV_FILE):
        save_expenses(SAMPLE_EXPENSES)
        return [dict(item) for item in SAMPLE_EXPENSES]
    rows = []
    with open(CSV_FILE, mode="r", newline="", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            try:
                rows.append({
                    "date": row["date"].strip(),
                    "category": row["category"].strip(),
                    "amount": float(row["amount"]),
                    "note": row.get("note", "").strip(),
                })
            except (KeyError, ValueError):
                continue
    return rows

def save_expenses(expenses):
    with open(CSV_FILE, mode="w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=["date", "category", "amount", "note"])
        writer.writeheader()
        writer.writerows(expenses)

if "logged_in" not in st.session_state:
    st.session_state.logged_in = False
if "expenses" not in st.session_state:
    st.session_state.expenses = load_expenses()

if not st.session_state.logged_in:
    st.title("💰 FinLedger — Sign In")
    with st.form("login"):
        email = st.text_input("Email", value="sanjana.karale@finledger.app")
        pwd = st.text_input("Password", type="password", value="sanjana123")
        if st.form_submit_button("Sign In as Sanjana Karale"):
            if email.strip() and pwd.strip():
                st.session_state.logged_in = True
                st.rerun()
    st.stop()

st.sidebar.write(f"**Account:** Sanjana Karale")
if st.sidebar.button("Sign Out"):
    st.session_state.logged_in = False
    st.rerun()

with st.sidebar.form("add_exp", clear_on_submit=True):
    d = st.date_input("Date", value=date(2026, 12, 17))
    cat = st.selectbox("Category", CATEGORIES)
    amt = st.number_input("Amount (₹)", min_value=0.01, step=10.0)
    note = st.text_input("Note")
    if st.form_submit_button("Add Expense"):
        st.session_state.expenses.append({"date": str(d), "category": cat, "amount": float(amt), "note": note.strip()})
        save_expenses(st.session_state.expenses)
        st.rerun()

df = pd.DataFrame(st.session_state.expenses)
df["month"] = pd.to_datetime(df["date"], errors="coerce").dt.strftime("%Y-%m")
sel_month = st.selectbox("Month Filter", ["ALL", "2026-10", "2026-11", "2026-12"])
sub = df if sel_month == "ALL" else df[df["month"] == sel_month]

total_spent = sub["amount"].sum() if not sub.empty else 0.0
days = 92 if sel_month == "ALL" else calendar.monthrange(*map(int, sel_month.split("-")))[1]
avg_day = total_spent / days if days else 0.0
top_cat = sub.groupby("category")["amount"].sum().idxmax() if not sub.empty else "—"

c1, c2, c3, c4 = st.columns(4)
c1.metric("Total Spent", f"₹{total_spent:,.2f}")
c2.metric("Highest Category", top_cat)
c3.metric("Average / Day", f"₹{avg_day:,.2f}")
c4.metric("Transactions", len(sub))
st.dataframe(sub[["date", "category", "amount", "note"]], use_container_width=True)
