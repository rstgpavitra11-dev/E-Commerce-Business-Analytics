import argparse

import pandas as pd
from sqlalchemy import inspect

from scripts.db import ROOT, make_engine

DATA_DIR = ROOT / "data" / "raw"

files = {
    "olist_orders_dataset.csv": "orders",
    "olist_order_items_dataset.csv": "order_items",
    "olist_customers_dataset.csv": "customers",
    "olist_products_dataset.csv": "products",
    "olist_order_payments_dataset.csv": "payments",
    "olist_order_reviews_dataset.csv": "reviews",
    "olist_sellers_dataset.csv": "sellers",
    "product_category_name_translation.csv": "category_translation",
}



def main():
    parser = argparse.ArgumentParser(description="Import Olist CSVs into MySQL.")
    parser.add_argument("--replace", action="store_true", help="Replace existing Olist tables.")
    args = parser.parse_args()
    missing = [name for name in files if not (DATA_DIR / name).is_file()]
    if missing:
        parser.error(f"Missing CSV files in {DATA_DIR}: {', '.join(missing)}")

    engine = make_engine()
    existing = set(inspect(engine).get_table_names()) & set(files.values())
    if existing and not args.replace:
        parser.error(f"Tables already exist: {', '.join(sorted(existing))}. "
                     "Use --replace only if they can be overwritten.")
    for filename, table_name in files.items():
        frame = pd.read_csv(DATA_DIR / filename)
        frame.to_sql(table_name, engine, if_exists="replace" if args.replace else "fail",
                     index=False, chunksize=1000)
        print(f"Imported {len(frame):,} rows into {table_name}")


if __name__ == "__main__":
    main()
