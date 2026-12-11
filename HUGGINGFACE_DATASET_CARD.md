---
license: cc-by-nc-4.0
language:
  - ko
  - en
tags:
  - ecommerce
  - naver
  - naver-shopping
  - smartstore
  - coupang
  - south-korea
  - retail
  - pricing
  - alternative-data
  - k-beauty
  - time-series
pretty_name: Naver Shopping, SmartStore & South Korea E-Commerce 4-Suite Dataset (Sample)
size_categories:
  - 1K<n<10K
configs:
  - config_name: 01_product_detail_variant_stock
    default: true
    data_files:
      - split: sample
        path: data/01_naver_product_detail_variant_stock_1200skus.parquet
  - config_name: 02_coupon_npay_net_price
    data_files:
      - split: sample
        path: data/02_naver_coupon_npay_net_price_1200skus.parquet
  - config_name: 03_cross_marketplace_price_parity
    data_files:
      - split: sample
        path: data/03_korea_cross_marketplace_price_parity_2000rows.parquet
  - config_name: 04_search_sponsored_ads_velocity
    data_files:
      - split: sample
        path: data/04_naver_search_sponsored_ads_velocity_2000rows.parquet
---

# Naver Shopping, SmartStore & South Korea E-Commerce Dataset (4-Suite Open Sample)

[![Portal](https://img.shields.io/badge/Enterprise%20Portal-kordatafeed.com-0284c7?style=flat-square)](https://kordatafeed.com)
[![Schema](https://img.shields.io/badge/Schema-4%20Tables%20%C2%B7%20102%20Normalized%20Fields-10b981?style=flat-square)](https://kordatafeed.com/schema.html)
[![Datarade](https://img.shields.io/badge/Datarade-Verified%20Storefront-38bdf8?style=flat-square)](https://kordatafeed.mydatastorefront.com)
[![Compliance](https://img.shields.io/badge/Compliance-100%25%20Public%20Web%20%C2%B7%20Zero--PII%20%C2%B7%20Non--MNPI-22c55e?style=flat-square)](https://kordatafeed.com/compliance.html)

Official 4-table evaluation sample and technical schema documentation for **KorDataFeed**'s South Korea e-commerce data infrastructure — indexing **50,000,000+ active SKUs** and **200,000,000+ daily observations** across **Naver Shopping (`네이버 쇼핑`)**, **Naver SmartStore (`스마트스토어` 3P)**, **Naver BrandStore (`브랜드스토어` 1P)**, and **Naver EP cross-marketplace price comparison** (benchmarking identical products against **Coupang**, **Gmarket**, **11st**, **SSG.com**, **LotteON**, and **Auction**).

- **Live 4-Table Interactive Terminal & Enterprise Portal:** https://kordatafeed.com
- **Full 102-Field Data Dictionary & REST API Docs:** https://kordatafeed.com/schema.html
- **Verified Datarade Data Storefront:** https://kordatafeed.mydatastorefront.com
- **Enterprise Feed / Custom 1,000-SKU PoC Desk:** `data@kordatafeed.com`

---

## 1. Four Distinct Production Tables Included in `data/`

Unlike surface-level web scrapes that only capture headline prices, this repository provides **four modular, non-overlapping datasets** (in both Zstd-compressed `.parquet` and UTF-8 BOM `.csv` formats) spanning the complete Korean digital retail funnel:

| # | Dataset Suite | Files in `data/` | Rows | Cols | Key Exclusive Telemetry |
| :- | :--- | :--- | ---: | ---: | :--- |
| **01** | **Product Detail & SKU Variant Inventory** | `01_naver_product_detail_variant_stock_1200skus.*` | `1,200` | `30` | Total SKU stock, **color/size option-level remaining stock JSON** (`variants_stock_breakdown_json`), variant surcharges, 1–5★ rating distribution, `[도착보장]` Arrival Guarantee badge |
| **02** | **Coupon Stack & NPay Net Effective Price** | `02_naver_coupon_npay_net_price_1200skus.*` | `1,200` | `26` | **1-KRW 4-tier checkout waterfall**: Gross price → Seller/Platform instant markdowns → Optimal auto-stacked coupons → **Naver Pay (NPay) point matrix** (Base, PayMoney, Bankbook, Plus Membership, Review) → **Buyer Net Effective Price** & total subsidy % |
| **03** | **Cross-Marketplace Price Parity** | `03_korea_cross_marketplace_price_parity_2000rows.*` | `2,000` | `22` | Entity-clustered `catalog_group_id` benchmarking live checkout prices & shipping fees across **BrandDirect 1P, SmartStore, Coupang (`쿠팡`), Gmarket (`G마켓`), 11st (`11번가`), SSG, LotteON & Auction** |
| **04** | **Keyword Search Rank, Paid Ads & Velocity** | `04_naver_search_sponsored_ads_velocity_2000rows.*` | `2,000` | `24` | Raw Korean search keyword (`search_keyword_kr`), **Paid Sponsored Ad (`is_sponsored_ad = true`) vs. Organic slot rank**, trailing purchase velocity (`recent_purchase_velocity_cnt`), review counts |

---

## 2. Primary Analytical & Quantitative Use Cases

1. **Marketplace Dynamic Repricing & Parity Auditing (Naver vs. Coupang):** Benchmark live selling prices, delivery thresholds, and hidden coupon/NPay subsidies across competing Korean marketplaces.
2. **Option-Level Sell-Through & Stockout Detection:** Track daily inventory depletion down to individual color/shade/size options on official 1P BrandStores and 3P SmartStores.
3. **Brand MAP Enforcement & Margin Erosion Analysis:** Measure true consumer net-effective prices (`buyer_net_effective_price_krw`) after stacked vouchers and NPay loyalty point rebates.
4. **Search Share-of-Shelf & Paid SEM Intelligence:** Quantify organic visibility vs. paid ad slot intensity across 500,000+ high-intent Korean retail search queries.
5. **Institutional Alternative Data (`KRX: 035420`, `NYSE: CPNG`, `KRX: 090430`):** 100% public commercial product facts with **strictly Zero PII and Zero MNPI** — compliant with South Korea PIPA, EU GDPR, and CCPA.

---

## 3. Quick-Start Analysis (`DuckDB` / `Python`)

Run `python examples/analyze_naver_sample.py` or execute directly in Python:

```python
import duckdb

con = duckdb.connect()

# 1) Inspect SKU option-level stock & 5-star ratings on official Naver BrandStores (1P)
print(con.execute("""
    SELECT
        sku_id, brand_name, channel_name,
        live_sale_price_krw, total_sku_stock_qty,
        in_stock_variant_count || '/' || variant_option_count AS active_variants,
        avg_rating_5pt, review_total_count, is_naver_arrival_guaranteed
    FROM read_parquet('data/01_naver_product_detail_variant_stock_1200skus.parquet')
    WHERE store_type = 'Naver_BrandStore_1P' AND variant_option_count >= 2
    ORDER BY review_total_count DESC
    LIMIT 8
""").df())

# 2) Decompose 4-tier checkout price waterfall & NPay point subsidy depth
print(con.execute("""
    SELECT
        brand_name,
        COUNT(*) AS skus,
        ROUND(AVG(gross_list_price_krw), 0) AS avg_gross_krw,
        ROUND(AVG(buyer_net_effective_price_krw), 0) AS avg_net_effective_krw,
        ROUND(AVG(npay_max_expected_pts), 0) AS avg_npay_pts,
        ROUND(AVG(effective_total_subsidy_pct), 2) AS avg_subsidy_pct
    FROM read_parquet('data/02_naver_coupon_npay_net_price_1200skus.parquet')
    WHERE store_type = 'Naver_BrandStore_1P'
    GROUP BY 1
    HAVING COUNT(*) >= 3
    ORDER BY avg_subsidy_pct DESC
    LIMIT 8
""").df())
```

---

## 4. Enterprise Cloud Delivery & Custom PoC

Full historical and daily/hourly partitions (**50M+ active Korean SKUs**) are delivered via **AWS S3, Snowflake Share, Google Cloud Storage, SFTP, or Sub-Second REST API**.

- **Portal & Live Terminal:** https://kordatafeed.com
- **Technical Schema (102 Fields):** https://kordatafeed.com/schema.html
- **Contact Data Engineering Desk:** `data@kordatafeed.com`

---
*Disclaimer: Independent third-party retail intelligence provider. KorDataFeed is not affiliated with, endorsed by, or sponsored by NAVER Corp., Coupang, Inc., or other referenced marketplaces.*
