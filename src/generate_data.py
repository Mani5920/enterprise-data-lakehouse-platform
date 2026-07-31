from pathlib import Path
import pandas as pd
import numpy as np

RAW = Path("data/raw")
RAW.mkdir(parents=True, exist_ok=True)

def main():
    rng = np.random.default_rng(42)
    customers = pd.DataFrame({
        "customer_id": range(1, 1001),
        "customer_name": [f"Customer {i}" for i in range(1, 1001)],
        "country": rng.choice(["UK","India","USA","Germany","France"], 1000),
        "segment": rng.choice(["SMB","Enterprise","Consumer"], 1000),
    })
    products = pd.DataFrame({
        "product_id": range(1, 101),
        "product_name": [f"Product {i}" for i in range(1, 101)],
        "category": rng.choice(["Hardware","Software","Service"], 100),
        "unit_cost": rng.uniform(10, 500, 100).round(2),
    })
    sales = pd.DataFrame({
        "sale_id": range(1, 10001),
        "customer_id": rng.integers(1, 1001, 10000),
        "product_id": rng.integers(1, 101, 10000),
        "quantity": rng.integers(1, 10, 10000),
        "sale_date": pd.to_datetime("2025-01-01") + pd.to_timedelta(rng.integers(0,365,10000), unit="D"),
        "unit_price": rng.uniform(20, 800, 10000).round(2),
    })
    employees = pd.DataFrame({
        "employee_id": range(1, 501),
        "department": rng.choice(["HR","Finance","IT","Sales","Operations"],500),
        "country": rng.choice(["UK","India","USA","Germany"],500),
        "salary": rng.integers(25000,120000,500),
    })
    iot = pd.DataFrame({
        "event_id": range(1, 20001),
        "device_id": rng.integers(1,201,20000),
        "event_time": pd.to_datetime("2025-01-01") + pd.to_timedelta(rng.integers(0,365*24*60,20000), unit="m"),
        "temperature": rng.normal(55,12,20000).round(2),
        "vibration": rng.normal(3,1,20000).round(2),
    })
    for name, df in {"customers":customers,"products":products,"sales":sales,"employees":employees,"iot":iot}.items():
        df.to_csv(RAW/f"{name}.csv", index=False)
    print("Synthetic source data generated.")

if __name__ == "__main__":
    main()
