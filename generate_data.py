   import numpy as np
import pandas as pd


def generate_student_performance(seed: int = 55, n_students: int = 1200) -> pd.DataFrame:
    rng = np.random.default_rng(seed)

    counties = ["Nairobi", "Mombasa", "Kisumu", "Nakuru", "Kiambu"]
    school_types = ["Public", "Private"]
    genders = ["Female", "Male"]

    county = rng.choice(counties, size=n_students, p=[0.26, 0.18, 0.18, 0.18, 0.20])
    school_type = rng.choice(school_types, size=n_students, p=[0.65, 0.35])
    gender = rng.choice(genders, size=n_students, p=[0.50, 0.50])

    study_hours = np.round(rng.normal(loc=10.5, scale=4.0, size=n_students).clip(1.0, 25.0), 1)
    # Inject a couple of clear outliers in study_hours for univariate outlier detection
    study_hours[7] = 36.5
    study_hours[42] = 39.0

    attendance_rate = np.round(rng.normal(loc=84.0, scale=10.0, size=n_students).clip(40.0, 100.0), 1)

    school_bonus = np.where(school_type == "Private", 5.0, 0.0)
    base_ability = (
        42.0
        + school_bonus
        + 1.35 * study_hours
        + 0.22 * (attendance_rate - 75.0)
        + rng.normal(loc=0.0, scale=8.5, size=n_students)
    )

    math_score = np.round(np.clip(base_ability + rng.normal(0, 5.0, size=n_students), 15, 100), 1)
    english_score = np.round(np.clip(base_ability + rng.normal(1.5, 4.5, size=n_students), 20, 100), 1)
    science_score = np.round(np.clip(base_ability + rng.normal(-0.5, 5.0, size=n_students), 15, 100), 1)

    df = pd.DataFrame({
        "student_id": [f"STU-{1000 + i}" for i in range(n_students)],
        "county": county,
        "school_type": school_type,
        "gender": gender,
        "study_hours": study_hours,
        "attendance_rate": attendance_rate,
        "math_score": math_score,
        "english_score": english_score,
        "science_score": science_score,
    })
    df.to_csv("student_performance.csv", index=False)
    return df


def generate_duka_data(seed: int = 2026) -> None:
    rng = np.random.default_rng(seed)

    # 1. Duka Electronics Sales (H1 2026)
    branches = ["Nairobi CBD", "Mombasa Nyali", "Kisumu Mega", "Nakuru West"]
    channels = ["In-Store", "Online", "Premium Online"]
    products = [
        ("Smartphone X1", 24000),
        ("Wireless Earbuds", 4500),
        ("32-inch Smart TV", 28500),
        ("Power Bank 20k", 3200),
        ("Laptop Stand", 2800),
    ]

    dates = pd.date_range("2026-01-01", "2026-06-30", freq="D")
    n_sales = 300
    chosen_dates = rng.choice(dates, size=n_sales)
    chosen_products = rng.choice(len(products), size=n_sales)
    quantities = rng.integers(1, 5, size=n_sales)
    unit_prices = np.array([products[i][1] for i in chosen_products])
    revenue = quantities * unit_prices

    duka_sales = pd.DataFrame({
        "order_id": [f"ORD-{1000 + i}" for i in range(n_sales)],
        "order_date": pd.to_datetime(chosen_dates).strftime("%Y-%m-%d"),
        "branch": rng.choice(branches, size=n_sales, p=[0.35, 0.30, 0.20, 0.15]),
        "channel": rng.choice(channels, size=n_sales, p=[0.45, 0.35, 0.20]),
        "product": [products[i][0] for i in chosen_products],
        "quantity": quantities,
        "unit_price": unit_prices,
        "revenue": revenue,
    })
    duka_sales.to_csv("duka_sales.csv", index=False)

    # 2. Agent Register
    agents = pd.DataFrame({
        "agent_id": [f"AGT-{i:03d}" for i in range(1, 26)],
        "agent_name": [f"Agent {i}" for i in range(1, 26)],
        "region": rng.choice(["Nairobi", "Mombasa", "Kisumu", "Nakuru"], size=25),
        "status": rng.choice(["Active", "Active", "Active", "Suspended"], size=25),
    })
    agents.to_csv("agents.csv", index=False)

    # 3. Mobile-Money Agent Transactions (with intentional messy records for cleaning)
    n_txns = 250
    valid_ids = [f"AGT-{i:03d}" for i in range(1, 26)]
    txn_agent_ids = list(rng.choice(valid_ids, size=n_txns))
    txn_agent_ids[5] = "AGT-999"
    txn_agent_ids[19] = "AGT-888"

    raw_types = rng.choice(
        ["CASH_IN", "cash-in", "Cash In", "CASH_OUT", "cash out", "TRANSFER", "transfer "],
        size=n_txns,
    )
    amounts = rng.normal(loc=5500, scale=2200, size=n_txns).round(2)
    amounts = np.clip(amounts, 200, None)
    amounts[3] = np.nan
    amounts[14] = np.nan
    amounts[8] = 95000.00
    amounts[27] = 110000.00

    base_txn_dates = pd.date_range("2026-01-01", "2026-06-30", freq="D")
    picked_dates = pd.to_datetime(rng.choice(base_txn_dates, size=n_txns))
    formatted_dates = [d.strftime("%Y-%m-%d") for d in picked_dates]
    formatted_dates[11] = picked_dates[11].strftime("%d/%m/%Y")

    agent_txns = pd.DataFrame({
        "txn_id": [f"TXN-{5000 + i}" for i in range(n_txns)],
        "agent_id": txn_agent_ids,
        "txn_date": formatted_dates,
        "txn_type": raw_types,
        "amount": amounts,
    })

    agent_txns = pd.concat([agent_txns, agent_txns.iloc[[0, 1]]], ignore_index=True)
    agent_txns.to_csv("agent_transactions.csv", index=False)

    print("Generated duka_sales.csv, agents.csv, and agent_transactions.csv")


def main() -> None:
    generate_student_performance(seed=55, n_students=1200)
    generate_duka_data(seed=2026)


if __name__ == "__main__":
    main()
