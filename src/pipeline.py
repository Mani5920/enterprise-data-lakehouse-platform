from pathlib import Path
import pandas as pd

RAW=Path("data/raw"); BRONZE=Path("data/processed/bronze"); SILVER=Path("data/processed/silver"); GOLD=Path("data/output/gold")
for p in [BRONZE,SILVER,GOLD]: p.mkdir(parents=True, exist_ok=True)

def main():
    required=["customers","products","sales","employees","iot"]
    if not all((RAW/f"{n}.csv").exists() for n in required):
        from src.generate_data import main as generate
        generate()
    frames={}
    for n in required:
        df=pd.read_csv(RAW/f"{n}.csv")
        df.to_parquet(BRONZE/f"{n}.parquet", index=False)
        df=df.drop_duplicates()
        df.columns=[c.strip().lower() for c in df.columns]
        df.to_parquet(SILVER/f"{n}.parquet", index=False)
        frames[n]=df
    sales=frames["sales"].merge(frames["customers"],on="customer_id").merge(frames["products"],on="product_id")
    sales["revenue"]=sales["quantity"]*sales["unit_price"]
    gold=sales.groupby(["country","segment","category"],as_index=False).agg(
        total_revenue=("revenue","sum"), orders=("sale_id","nunique"), units=("quantity","sum")
    )
    gold.to_parquet(GOLD/"sales_kpis.parquet",index=False)
    gold.to_csv(GOLD/"sales_kpis.csv",index=False)
    print(gold.head())
if __name__=="__main__": main()
