# Naver Shopping, SmartStore & South Korea E-Commerce Dataset (4-Suite Open Sample + Live API)

[![Live API Console](https://img.shields.io/badge/Live_API_Console-30_Free_Trial_Credits-0284c7?style=flat-square)](https://api.kordatafeed.com/app/?mode=register&tab=api&lang=en)
[![OpenAPI Docs](https://img.shields.io/badge/OpenAPI_Docs-5_Naver_Endpoints-10b981?style=flat-square)](https://api.kordatafeed.com/docs)
[![Portal](https://img.shields.io/badge/Portal-kordatafeed.com-0ea5e9?style=flat-square)](https://kordatafeed.com)
[![Compliance](https://img.shields.io/badge/Compliance-Zero_PII_%C2%B7_Non--MNPI-22c55e?style=flat-square)](https://kordatafeed.com/compliance.html)
[![Schema](https://img.shields.io/badge/Schema-4%20Tables%20%C2%B7%20102%20Normalized%20Fields-10b981?style=flat-square)](https://kordatafeed.com/schema.html)
[![Datarade](https://img.shields.io/badge/Datarade-Verified%20Storefront-38bdf8?style=flat-square)](https://kordatafeed.mydatastorefront.com)
[![Apify Store](https://img.shields.io/badge/Apify_Store-5_Naver_Actors-ff9013?style=flat-square)](https://apify.com/kordatafeed)

Official 4-table evaluation sample and technical schema documentation for **KorDataFeed**'s South Korea e-commerce data infrastructure — indexing **50,000,000+ active SKUs** and **200,000,000+ daily observations** across **Naver Shopping (`네이버 쇼핑`)**, **Naver SmartStore (`스마트스토어` 3P)**, **Naver BrandStore (`브랜드스토어` 1P)**, and **Naver EP cross-marketplace price comparison** (benchmarking identical products against **Coupang**, **Gmarket**, **11st**, **SSG.com**, **LotteON**, and **Auction**).

---

<!-- KDF_LIVE_BENCHMARK_START -->
## Live Benchmark & Quick Try (2026-07-31 Naver API Sunset Ready)

> **2026-07-31 Naver Official Shopping Open API (`shop.json`) Sunset Notice:** Naver's legacy Shopping Search Open API shuts down permanently on **July 31, 2026**. **KorDataFeed** is unaffected and provides a zero-downtime drop-in replacement (organic vs. `is_ad` ranking, no 1,000-item cap, plus full SmartStore/BrandStore depth).

### Live Blind Benchmark (`brand.naver.com` Production SKUs)

Tested head-to-head on identical live BrandStore SKUs ([`dailylike/5304266139`](https://brand.naver.com/dailylike/products/5304266139) & [`popofancy/11314548029`](https://brand.naver.com/popofancy/products/11314548029)):

| Production Capability | KorDataFeed (Live Verified) | Common Naver Scrapers (Blind-Tested) |
| :--- | :--- | :--- |
| **210-Option Variant Stock (`dailylike`)** | **210 / 210 exact child SKUs** (`177` in stock, per-option `stock_quantity` & `addon_price_krw`) | **0 / 5 returned variants** (`options: null`, coarse total only, or `HTTP 404` on `brand.naver.com`) |
| **Hidden `알림받기` Voucher (`popofancy`)** | **Captured** (`TALK_FRIEND` 3% downloadable coupon, `20,000 KRW` min spend, `policy_no`, expiry) | **4 / 5 missed** hidden follower coupons (empty store data, missing fields, or `HTTP 404`) |
| **7-Tier NPay Net Price & Raw JSON** | **Full 7-tier NPay waterfall** (`12,900 -> 10,815 KRW` net) + **`include_raw=true`** unmodified JSON (`0` surcharge) | Missing NPay tiers / sticker price only; no unmodified raw upstream JSON passthrough |
| **Billing & Reliability** | **Charge only on `HTTP 200`** (auto-refund on failure · `180s` cache `0` cost · `$0` Direct API start fee) | High start fees (`$0.005/run`), `$4.99-$10/1K` stacked surcharges, or `65.6%` 30-day success / timeouts |

### Quick Try & Instant Onboarding

- 🚀 **Direct REST API (30 Free Trial Credits · Zero Start Fee):** [https://api.kordatafeed.com/app/?mode=register&tab=api&lang=en](https://api.kordatafeed.com/app/?mode=register&tab=api&lang=en)
- 💳 **Pay-Per-Event on Apify (`$2.99–$3.99/1K`, `$0.0005` flat start — 10x lower than `$0.005/GB` actors):** [https://apify.com/kordatafeed](https://apify.com/kordatafeed)
- 💬 **100K–1M+ QPD Volume Pricing / 5-Sec Raw JSON Proof (Send 1 SKU URL):** Telegram [`@shopee_naver_api`](https://t.me/shopee_naver_api) | Email [`data@kordatafeed.com`](mailto:data@kordatafeed.com)
<!-- KDF_LIVE_BENCHMARK_END -->

---

## Live Real-Time API Console (`api.kordatafeed.com`)

Need live JSON instead of static snapshots? **[KorDataFeed Real-Time Naver API Console](https://api.kordatafeed.com/app/?mode=register&tab=api&lang=en)** exposes **5 independent HTTP endpoints** for production Naver Shopping, SmartStore (3P), BrandStore (1P), and cross-marketplace pricing workflows:

| Endpoint | Module | Key Structured Output |
| :--- | :--- | :--- |
| `POST /api/v1/naver/search` | **Keyword Search & Ads** | Organic SERP ranks, paid sponsored ad flags (`is_sponsored_ad`), card prices, review & order counts |
| `POST /api/v1/naver/parity` | **Cross-Marketplace Parity** | Catalog-matched live prices & seller offers across Naver, Coupang, Gmarket, 11st, SSG & LotteON |
| `POST /api/v1/naver/detail` | **Variant Stock Detail** | SmartStore & BrandStore SKU details, full child-option (color/size) exact stock quantities & shipping |
| `POST /api/v1/naver/benefits` | **Regular Coupons & 7-Tier NPay** | Downloadable coupons, 7-tier Naver Pay (NPay) point breakdown, card promos & buyer net effective price |
| `POST /api/v1/naver/mega-coupon` | **Hidden Mega Coupons** | Store-follow / brand event mega coupons, spend thresholds & validity windows |

- **Free Trial Console:** Register with email verification at **https://api.kordatafeed.com/app/?mode=register&tab=api&lang=en** to receive **30 free trial credits** and test all 5 endpoints directly in the browser or via API key.
- **Interactive OpenAPI / Swagger Docs:** **https://api.kordatafeed.com/docs**
- **Billing & Cache Rules:** **Charge only on `200 OK`** — failed upstream calls trigger automatic instant credit refund. Repeated calls with identical parameters within **180s** hit cache at **0 credits** (`X-Cache-Status: HIT`).
- **Quick Python Example (`requests.post`):**

```python
import requests

resp = requests.post(
    "https://api.kordatafeed.com/api/v1/naver/detail",
    headers={"X-API-Key": "kdf_live_YOUR_API_KEY"},
    json={"url": "https://brand.naver.com/dailylike/products/5304266139"},
    timeout=30,
).json()
print(resp["data"]["sale_price_krw"], resp["data"]["total_stock"], resp["credits_charged"])
```

---

## 1. Four Distinct Production Tables Included in `data/`

This repository provides **four modular, non-overlapping datasets** (in both Zstd-compressed `.parquet` and UTF-8 BOM `.csv` formats) spanning the South Korean digital retail funnel:

| # | Dataset Suite | Files in `data/` | Rows | Cols | Key Telemetry |
| :- | :--- | :--- | ---: | ---: | :--- |
| **01** | **Product Detail & SKU Variant Inventory** | `01_naver_product_detail_variant_stock_1200skus.*` | `1,200` | `30` | Total SKU stock, **color/size option-level remaining stock JSON** (`variants_stock_breakdown_json`), variant surcharges, 1–5★ rating distribution, `[도착보장]` Arrival Guarantee badge |
| **02** | **Coupon Stack & NPay Net Effective Price** | `02_naver_coupon_npay_net_price_1200skus.*` | `1,200` | `26` | **1-KRW 4-tier checkout waterfall**: Gross price → Seller/Platform instant markdowns → Optimal auto-stacked coupons → **7-tier Naver Pay (NPay) point matrix** → **Buyer Net Effective Price** & total subsidy % |
| **03** | **Cross-Marketplace Price Parity** | `03_korea_cross_marketplace_price_parity_2000rows.*` | `2,000` | `22` | Entity-clustered `catalog_group_id` benchmarking live checkout prices & shipping fees across **BrandDirect 1P, SmartStore, Coupang (`쿠팡`), Gmarket (`G마켓`), 11st (`11번가`), SSG, LotteON & Auction** |
| **04** | **Keyword Search Rank, Paid Ads & Velocity** | `04_naver_search_sponsored_ads_velocity_2000rows.*` | `2,000` | `24` | Raw Korean search keyword (`search_keyword_kr`), **Paid Sponsored Ad (`is_sponsored_ad = true`) vs. Organic slot rank**, trailing purchase velocity (`recent_purchase_velocity_cnt`), review counts |

---

## 2. Primary Analytical & Quantitative Use Cases

1. **Marketplace Repricing & Parity Auditing (Naver vs. Coupang):** Compare live selling prices, delivery thresholds, and stacked coupon/NPay subsidies across Korean marketplaces.
2. **Option-Level Sell-Through & Stockout Detection:** Track daily inventory changes down to individual color, shade, or size variants on official 1P BrandStores and 3P SmartStores.
3. **Brand MAP Tracking & Net-Price Analysis:** Compute actual buyer net-effective prices (`buyer_net_effective_price_krw`) after regular vouchers, hidden mega coupons, and NPay loyalty point rebates.
4. **Search Share-of-Shelf & Paid SEM Tracking:** Separate organic visibility from paid ad slot intensity across high-intent Korean retail search keywords.
5. **Public Retail Alternative Data (`KRX: 035420`, `NYSE: CPNG`, `KRX: 090430`):** 100% public commercial product facts with **strictly Zero PII and Zero MNPI** — aligned with South Korea PIPA, EU GDPR, and CCPA.

---

## 3. Quick-Start Local Analysis (`DuckDB` / `Python`)

Run `python examples/analyze_naver_sample.py` or query the bundled Parquet files directly:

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

## 4. Enterprise Cloud Delivery & Real-Time Access

Full historical and daily/hourly partitions (**50M+ active Korean SKUs**) are available via **AWS S3, Snowflake Share, Google Cloud Storage, SFTP**, or on-demand via the **5-endpoint Real-Time API (`https://api.kordatafeed.com/app/`)**.

---

## Official Links, Schema & Citations

- **Live API Console (30 Free Trial Credits):** https://api.kordatafeed.com/app/
- **OpenAPI / Swagger Reference:** https://api.kordatafeed.com/docs
- **Official Portal & Live 4-Table Preview:** https://kordatafeed.com
- **Naver Shopping API Guide (EN / ZH):** https://kordatafeed.com/naver-shopping-api.html · https://kordatafeed.com/zh/naver-crawler-api.html
- **102-Field Data Dictionary & Compliance (Zero PII / Non-MNPI):** https://kordatafeed.com/schema.html · https://kordatafeed.com/compliance.html
- **CERN Zenodo Permanent DOIs:** [`10.5281/zenodo.25132075`](https://doi.org/10.5281/zenodo.25132075) · [`10.5281/zenodo.25132079`](https://doi.org/10.5281/zenodo.25132079)
- **Enterprise Bulk Parquet (S3 / Snowflake) & Custom QPS:** `data@kordatafeed.com` (custom licensing scoped by coverage, cadence, and QPS)

*Keywords: naver scraper, naver api, naver shopping api, naver smartstore api, naver crawler, Naver 爬虫 API, 네이버 쇼핑 크롤링 API, 스마트스토어 데이터.*

---
*Disclaimer: Independent third-party retail intelligence provider. KorDataFeed is not affiliated with, endorsed by, or sponsored by NAVER Corp., Coupang, Inc., or other referenced marketplaces.*