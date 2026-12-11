# -*- coding: utf-8 -*-
"""Quick-start analytics across all 4 KorDataFeed South Korea E-Commerce sample tables (supports DuckDB or zero-dependency Python CSV)."""
import csv
import os

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(BASE, "data")

try:
    import duckdb
    con = duckdb.connect()
    print("=== 1. Naver Product Detail & Option-Level Variant Stock (1,200 SKUs · 30 Cols) ===")
    print(con.execute(f"""
        SELECT store_type, COUNT(*) AS skus, SUM(variant_option_count) AS total_variants,
               ROUND(AVG(avg_rating_5pt), 2) AS mean_rating
        FROM read_parquet('{os.path.join(DATA, "01_naver_product_detail_variant_stock_1200skus.parquet")}')
        GROUP BY 1
    """).fetchall())

    print("\n=== 2. Coupon Stack & NPay Net Effective Price Waterfall (1,200 SKUs · 26 Cols) ===")
    print(con.execute(f"""
        SELECT store_type, COUNT(*) AS skus,
               ROUND(AVG(gross_list_price_krw), 0) AS avg_gross_krw,
               ROUND(AVG(buyer_net_effective_price_krw), 0) AS avg_net_krw,
               ROUND(AVG(effective_total_subsidy_pct), 2) AS avg_subsidy_pct
        FROM read_parquet('{os.path.join(DATA, "02_naver_coupon_npay_net_price_1200skus.parquet")}')
        GROUP BY 1
    """).fetchall())
except ImportError:
    for fn in sorted(os.listdir(DATA)):
        if fn.endswith(".csv"):
            with open(os.path.join(DATA, fn), "r", encoding="utf-8-sig") as f:
                r = list(csv.reader(f))
            print(f"{fn}: {len(r)-1} rows x {len(r[0])} cols")
