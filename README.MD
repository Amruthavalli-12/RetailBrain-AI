# RetailBrain AI – L0
### Data Understanding, Investigation and Business Insights for a Two-Store Bread Business

## 1. Project Overview

RetailBrain AI is a data-driven business analysis project developed as part of the **AI Super 20 program**.

The project focuses on helping Nisha, who manages two bakery shops, understand her sales records, identify data-quality problems, investigate unusual transactions and generate reliable business insights.

The main objective of L0 is to establish trustworthy sales data before building advanced AI-based business solutions.

## 2. Business Scenario

Nisha operates two bakery shops:

- **College Road Shop:** Located near a college and mainly serves students.
- **Residential Colony Shop:** Located in a residential area and mainly serves families.

Customers purchase products through counter sales and online orders.

### Products

1. Milk Bread
2. Whole-Wheat Bread
3. White Bread
4. Pav Bun
5. Sweet Bun

The project analyses two consecutive weeks of sales records, from **1 December 2026 to 14 December 2026**.

*Note: All business records and transaction data used in this project are fictional and created for educational and demonstration purposes.*

## 3. Project Objectives

- Understand the business and its reporting requirements.
- Combine and inspect sales records.
- Identify duplicate uploads and missing reports.
- Distinguish genuine similar purchases from duplicate transactions.
- Clean sales data using evidence.
- Reconcile daily reports with transaction records.
- Investigate special event orders.
- Analyse product and store-wise sales.
- Produce reliable business insights.
- Independently verify the final sales summary.
- Test business decisions through simulated shop-owner scenarios.

## 4. Dataset Description

The project uses three primary CSV datasets.

| Dataset | Description |
|---|---|
| `raw_sales_transactions.csv` | Raw sales transaction records |
| `daily_report_status.csv` | Daily report arrival status and reported sales |
| `investigation_cases.csv` | Identified data-quality and investigation cases |

### Raw Sales Dataset

Contains transaction details such as:

- Record ID and Transaction ID
- Date and Store Information
- Customer ID
- Product and Quantity
- Unit Price, Discount and Net Sales
- Sales Channel and Order Type
- Source Spreadsheet and Upload Batch
- Record Status

### Daily Report Dataset

Contains daily report dates, store details, report status and reported sales amounts.

### Investigation Dataset

Documents the five important investigation cases discovered during the analysis.

## 5. Data Quality Investigation

The initial sales dataset contained **1,177 records**.

The investigation identified the following situations:

### Case 1: Duplicate Upload

Transaction `TX00259` appeared twice in two different spreadsheet uploads.

The duplicate upload was identified using transaction details and source information.

### Case 2: Missing Daily Report

The daily report for College Road Shop on 10 December 2026 was missing.

However, transaction records showed sales of ₹4,453.

A missing report was not treated as zero sales.

### Case 3: Confirmed Zero Sales

Residential Colony Shop reported zero sales on 7 December 2026.

The report was received and transaction records also confirmed zero sales.

### Case 4: Genuine Similar Purchases

Two different customers purchased the same product with the same quantity and sales amount.

Both transactions were legitimate and retained.

### Case 5: College Event Order

A special college event order was identified:

- Date: 9 December 2026
- Store: College Road Shop
- Product: Milk Bread
- Quantity: 120 packets
- Sales Amount: ₹4,800
- Event: Annual College Seminar

This order was separated from regular demand analysis.

## 6. Data Cleaning

The raw dataset was inspected and validated before cleaning.

The duplicate transaction upload was removed, while legitimate similar purchases were retained.

### Cleaning Results

| Description | Records |
|---|---:|
| Original records | 1,177 |
| Duplicate upload removed | 1 |
| Cleaned records | 1,176 |
| Unique transaction IDs after cleaning | 1,176 |

The cleaned dataset was saved as:

`data/cleaned/clean_sales_transactions.csv`

## 7. Sales Analysis Results

### Overall Sales

| Metric | Result |
|---|---:|
| Total Net Sales | ₹140,974 |
| Total Quantity Sold | 3,801 |
| Cleaned Transaction Records | 1,176 |

### Store-wise Sales

| Store | Net Sales | Quantity Sold |
|---|---:|---:|
| College Road Shop | ₹77,575 | 2,072 |
| Residential Colony Shop | ₹63,399 | 1,729 |

College Road Shop recorded higher sales than Residential Colony Shop.

Even after excluding the special college event order, College Road Shop recorded higher regular sales.

### Product-wise Sales

| Product | Quantity Sold | Net Sales |
|---|---:|---:|
| Milk Bread | 1,220 | ₹48,522 |
| Whole-Wheat Bread | 737 | ₹40,215 |
| White Bread | 701 | ₹26,436 |
| Pav Bun | 616 | ₹15,298 |
| Sweet Bun | 527 | ₹10,503 |

Milk Bread was the highest-selling product by quantity and sales amount.

Sweet Bun recorded the lowest quantity sold.

## 8. Whole-Wheat Bread Trend Analysis

Whole-Wheat Bread was investigated because of a concern that its sales had decreased.

| Period | Quantity Sold | Sales |
|---|---:|---:|
| Week 1 | 364 | ₹19,810 |
| Week 2 | 373 | ₹20,405 |

The second week showed an increase of 9 packets in quantity sold.

Therefore, the available two-week records do not support the claim that Whole-Wheat Bread sales declined.

Longer-term records would be required to identify a reliable trend.

## 9. Report Reconciliation

Daily reports were compared with cleaned transaction records.

- 27 daily reports were received.
- 1 daily report was missing.
- All 27 received reports matched the cleaned transaction totals.
- The confirmed zero-sales report was correctly identified.
- The missing report was not interpreted as zero sales.

The missing report was for College Road Shop on 10 December 2026, where transaction records showed ₹4,453 in actual sales.

## 10. Independent Verification of Final Sales Summary

An independent Python script, `independent_sales_verification.py`, was created to verify the final sales summary using the cleaned transaction dataset.

The script independently recalculated overall sales, total quantity, record count, unique transaction IDs and store-wise sales.

### Verification Results

| Verification | Expected Result | Actual Result | Status |
|---|---:|---:|---|
| Total Sales | ₹140,974 | ₹140,974 | Passed |
| Total Quantity | 3,801 | 3,801 | Passed |
| Cleaned Records | 1,176 | 1,176 | Passed |
| Unique Transactions | 1,176 | 1,176 | Passed |
| College Road Shop Sales | ₹77,575 | ₹77,575 | Passed |
| Residential Colony Shop Sales | ₹63,399 | ₹63,399 | Passed |

All independent verification checks passed.

## 11. Simulated Shop-Owner Questions and Scenario Tests

To understand how business decisions should be made, four questions were prepared and tested using the fictional business records.

**Note:** These are simulated shop-owner scenarios, not a record of an actual interview with Nisha.

### Question 1: Should special college event orders be included in regular demand?

**Test result:**

- Event quantity: 120 packets.
- Event sales: ₹4,800.
- Regular sales after excluding the event: ₹136,174.

**Decision:** Keep event orders in overall sales reporting but separate them from regular demand analysis.

### Question 2: Should a missing daily report be treated as zero sales?

**Test result:**

- Store: College Road Shop.
- Date: 10 December 2026.
- Report status: Missing.
- Actual transaction sales: ₹4,453.

**Decision:** A missing report must not be treated as zero sales.

### Question 3: Should similar purchases by different customers be deleted?

**Test result:**

- Transaction IDs: TX01218 and TX01219.
- Product: Whole-Wheat Bread.
- Quantity: 3 packets each.
- Different customers: 2.

**Decision:** Both transactions are legitimate and should be retained.

### Question 4: Can we conclude that Whole-Wheat Bread sales are declining?

**Test result:**

- Week 1 quantity: 364 packets.
- Week 2 quantity: 373 packets.
- Difference: Increase of 9 packets.

**Decision:** The two-week records do not support a decline. More historical data is needed for a reliable long-term conclusion.

All four scenario tests passed.

## 12. Key Business Insights

1. College Road Shop generated higher overall sales.
2. Milk Bread was the most popular product.
3. Sweet Bun had the lowest sales quantity.
4. A duplicate upload affected the original dataset.
5. Similar purchases by different customers were legitimate.
6. Special event orders should be considered separately when analysing regular demand.
7. Missing reports and confirmed zero-sales reports must be treated differently.
8. Whole-Wheat Bread did not show a decline between the two observed weeks.
9. Independent verification confirmed the final sales summary.
10. Simulated scenario tests supported the business decisions made during the investigation.

## 13. Tools and Technologies

- Python 3
- Pandas
- Visual Studio Code
- CSV datasets
- Git and GitHub

## 14. Project Structure

```text

RetailBrain-AI/
│
├── .gitignore
├── README.MD
├── requirements.txt
│
├── data/
│   ├── raw_sales_transactions.csv
│   ├── daily_report_status.csv
│   ├── investigation_cases.csv
│   ├── cleaned/
│   │   └── clean_sales_transactions.csv
│   └── inventory/
│       └── current_stock.csv
│
├── evidence/
│   ├── 01_data_inspection.png
│   ├── 02_data_cleaning.png
│   ├── 03_report_reconciliation.png
│   ├── 04_sales_verification.png
│   └── 05_owner_scenario_tests.png
│
├── reports/
│   ├── L0_business_insights.md
│   ├── L0_Task7_Evidence_Checklist.md
│   ├── purchase_order.csv
│   └── purchase_cost_report.csv
│
└── src/
    ├── data_inspection.py
    ├── data_cleaning.py
    ├── data_validation.py
    ├── sales_analysis.py
    ├── report_reconciliation.py
    ├── event_order_analysis.py
    ├── product_trend_analysis.py
    ├── independent_sales_verification.py
    ├── owner_question_scenario_tests.py
    ├── task7_evidence_verification.py
    ├── demand_analysis.py
    ├── store_demand_analysis.py
    ├── normal_demand_analysis.py
    ├── inventory_recommendation.py
    ├── purchase_order_calculator.py
    ├── purchase_order_validation.py
    └── purchase_cost_analysis.py

```

## 15. How to Run the Project

### Step 1: Clone the repository

```bash
git clone https://github.com/Amruthavalli-12/RetailBrain-AI.git
```

### Step 2: Navigate to the project folder

```bash
cd RetailBrain-AI
```

### Step 3: Install the required libraries

```bash
pip install -r requirements.txt
```

### Step 4: Run the L0 Python scripts

Run the scripts from the project root directory.

```bash
python src/data_inspection.py
python src/data_validation.py
python src/data_cleaning.py
python src/sales_analysis.py
python src/report_reconciliation.py
python src/event_order_analysis.py
python src/product_trend_analysis.py
python src/independent_sales_verification.py
python src/owner_question_scenario_tests.py
```

The cleaning script should be run before scripts that use the cleaned transaction dataset.

Additional demand and inventory analysis scripts can be executed using the corresponding input files.

## 16. Limitations

- The datasets are fictional and used for demonstration.
- Only two weeks of sales data are available.
- Actual inventory movement and stockout records are unavailable.
- Customer demand may differ from recorded sales when products are out of stock.
- Longer-term data is needed for reliable seasonal and trend analysis.
- Inventory and purchase recommendations depend on illustrative stock values and assumptions.

## 17. Future Scope

- Improve demand forecasting using historical sales data.
- Integrate actual inventory information.
- Develop intelligent purchase-order recommendations.
- Identify potential wastage and stock shortages.
- Build a natural-language AI assistant for Nisha.
- Generate automated business reports and recommendations.

## 18. Conclusion

RetailBrain AI – L0 establishes a reliable foundation for business decision-making by inspecting, investigating, cleaning and analysing bakery sales records.

The project demonstrates the importance of data quality and evidence-based analysis before introducing advanced AI solutions.

Duplicate uploads were identified, legitimate purchases were retained, daily reports were reconciled, and special event orders were separated from regular demand analysis.

Independent verification and simulated scenario tests provided additional evidence supporting the final findings.

The insights generated can help Nisha understand store performance, product sales and reporting issues and prepare for more intelligent business automation in future levels.

---

**Project:** RetailBrain AI  
**Program:** AI Super 20  
**Level:** L0 – Data Understanding and Business Insights  
**Developer:** Amruthavalli Supriya