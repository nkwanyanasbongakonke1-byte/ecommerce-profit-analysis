# E-Commerce Revenue & Margin Analysis (Python)

An end-to-end exploratory data analysis of **9,994 retail order line items** (2015–2018) built with Python, Pandas, Matplotlib, and Seaborn to uncover why high-revenue categories underperform on net profit—and where discounting is eroding margins.

## Executive Summary (KPIs)
- **Total Sales:** $2,297,200.86
- **Total Profit:** $286,397.02 (**12.47%** overall margin)
- **Unique Orders:** 5,009
- **Line-Item Return Rate:** 8.00% (800 returned line items)

## Data Cleaning & Engineering (`01_inspect_and_clean.py`)
- Inspected raw `superstore.csv` and discovered **three stacked tables** (`Orders`, `People`, and `Returns`) inside a single CSV export, causing 806 missing-value rows and 504 duplicate rows.
- Separated `Orders` (9,994 rows) from `Returns`, deduplicated returned `Order ID`s, and engineered `Is Returned`, `Profit Margin (%)`, and `Shipping Days`.
- Converted `Order Date` and `Ship Date` to `datetime` and enforced integer types on `Row ID` and `Quantity`.

## Key Findings

### 1. Furniture Generates Volume Without Margin
While **Furniture** brought in **$742.00K** in sales (more than Office Supplies at $719.05K), it delivered only **$18.45K** in profit (**2.49% margin**), compared to **17.40%** in Technology and **17.04%** in Office Supplies.

<img src="charts/01_category_sales_vs_profit.png" width="750">

### 2. Three Sub-Categories Drive Real Losses
**Tables** (-$17,725.48, -8.56% margin), **Bookcases** (-$3,472.56, -3.02% margin), and **Supplies** (-$1,189.10, -2.55% margin) are actively losing money despite strong order volume.

<img src="charts/02_subcategory_profit.png" width="750">

### 3. Heavy Discounting (>20%) Destroys Order Profit
| Discount Tier | Line Items | Avg Profit / Item | Total Profit |
|---|---:|---:|---:|
| No Discount (0%) | 4,798 | +$66.90 | +$320,987.60 |
| Low (1–20%) | 3,803 | +$26.50 | +$100,785.47 |
| Heavy (>20%) | 1,393 | -$97.18 | -$135,376.06 |

Discounts above **20%** wiped out **$135,376.06** in profit—turning profitable orders into consistent losses.

<img src="charts/03_discount_vs_profit.png" width="750">

### 4. Strong Q4 Seasonality (2015–2018)
Revenue peaks sharply every Q4 (Nov–Dec), creating an opportunity to tighten discount rules ahead of holiday demand.

<img src="charts/04_monthly_sales_trend.png" width="750">

## Business Recommendations
1. **Cap standard discounts at 20%:** Require manager sign-off for any discount above 20% to stop the -$135.4K margin bleed.
2. **Reprice or bundle Tables & Bookcases:** Audit shipping costs and supplier pricing on Furniture loss leaders, or bundle them with high-margin Office Supplies/Technology accessories.
3. **Prioritize Q4 stock on Technology & Office Supplies:** Focus holiday promotions on high-margin sub-categories (Copiers, Phones, Accessories, Paper) rather than deep-discounting Furniture.

## Project Structure & How to Run
```text
├── 01_inspect_and_clean.py   # Raw data audit, table separation & feature engineering
├── 02_kpi_summary.py         # Executive KPIs, category/sub-category & discount tables
├── 03_visualizations.py      # Generates the 4 PNG charts in charts/
├── charts/                   # Output visualizations
├── requirements.txt          # Python dependencies
└── superstore.csv            # Raw dataset
