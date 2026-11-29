# Olist E-Commerce Business Analytics

An analytics dashboard for a Brazilian online marketplace. The project imports Olist's public CSV data into MySQL, answers business questions in SQL, and visualizes sales and operations in Streamlit.

![Overview of the Olist analytics dashboard](reports/dashboard_overview.png)

## What the dashboard covers

| View | Business question |
| --- | --- |
| [Monthly revenue](reports/monthly_revenue.png) | How do delivered-order payments change over time? |
| [Product categories](reports/category_analysis.png) | Which categories generate the most item sales? |
| [Seller performance](reports/seller_performance.png) | Which sellers lead by sales and order volume? |
| [Customer experience](reports/customer_experience.png) | How do deliveries and review scores vary? |
| [Business insights](reports/business_Insights.png) | Which month and category stand out? |

**Stack:** Python · MySQL · SQLAlchemy · pandas · Streamlit · Plotly

## Run locally

1. Clone this repo, then open it in a terminal:

   ```bash
   git clone https://github.com/rstgpavitra11-dev/E-Commerce-Business-Analytics.git
   cd E-Commerce-Business-Analytics
   python -m venv .venv
   ```

   Activate the environment with `source .venv/bin/activate` on macOS/Linux or `.\.venv\Scripts\Activate.ps1` in PowerShell, then run `python -m pip install -r requirements.txt`.

2. Start MySQL 8+ and create a dedicated schema:

   ```sql
   CREATE DATABASE ecommerce_analytics CHARACTER SET utf8mb4;
   ```

   Copy `.env.example` to `.env` and enter the credentials of a MySQL user allowed to create and populate tables in that schema. Use a read-only user for the dashboard if you run it separately. Never commit `.env`.

3. Download the [Brazilian E-Commerce Public Dataset by Olist](https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce). Extract the CSVs into `data/raw/` without renaming them. The [loader](scripts/load_data.py) lists the eight required files. Raw data is not bundled.

4. From the repository root, import the data and start the dashboard:

   ```bash
   python -m scripts.load_data
   python -m streamlit run app/dashboard.py
   ```

   Use `python -m scripts.load_data --replace` only if you intend to overwrite the existing Olist tables. To explore the queries independently, open [the SQL workbook](sql/01_business_analysis.sql) in MySQL after importing the data. If you chose another schema name, change its opening `USE` statement.

## Reading the numbers

- The source data is in BRL. INR values use a fixed illustrative conversion of **₹17.25 per BRL**, not a live exchange rate.
- Headline revenue sums payments for delivered orders. Category and seller sales sum item prices and cover the full delivered history, so they are not directly comparable with date-filtered headline revenue.
- Screenshots are sample outputs from the original project, not a live report.

## Project files

- `app/dashboard.py`: Streamlit dashboard
- `scripts/`: database configuration, CSV import, and monthly revenue export
- `sql/01_business_analysis.sql`: standalone SQL queries
- `reports/`: screenshots and sample monthly revenue export

## Credits

Academic team project by **Pavitra Rastogi** and **Ujjwal Pandey**. The [original repository](https://github.com/UjjwalPandey-boop/ecommerce-business-analytics) was published by Ujjwal. Dataset provided by Olist.
