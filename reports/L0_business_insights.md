

# RetailBrain AI – L0 Business Insights Report

## 1. Project Overview

RetailBrain AI is a data-driven bakery sales analysis project developed as part of the AI Super 20 program.

The purpose of this L0 investigation is to understand sales records, identify data-quality issues, validate business information, and generate reliable insights to help bakery owner Nisha make better business decisions.

### Business Scenario

Nisha operates two bakery shops:

- **College Road Shop** – College area.
- **Residential Colony Shop** – Residential area.

The analysis covers 1 December 2026 to 14 December 2026.

**Note:** All business records and transaction data used in this project are fictional and created for educational and demonstration purposes.

## 2. Dataset Information

Three primary datasets were used:

1. `raw_sales_transactions.csv`
2. `daily_report_status.csv`
3. `investigation_cases.csv`

The original transaction dataset contains 1,177 records. After removing one confirmed duplicate upload, the cleaned transaction dataset contains 1,176 records.

The cleaned transaction dataset is stored at:

`data/cleaned/clean_sales_transactions.csv`

## 3. Overall Sales Analysis

The overall sales summary was calculated using the cleaned transaction dataset.

| Metric | Result |
|---|---:|
| Total Sales | ₹1,40,974 |
| Total Quantity Sold | 3,801 |
| Total Records After Cleaning | 1,176 |
| Best-Selling Product | Milk Bread (by quantity and sales) |
| Lowest-Selling Product | Sweet Bun (by quantity and sales) |

Milk Bread generated the highest sales and recorded the highest quantity sold among the five products.

Sweet Bun recorded the lowest sales and quantity sold.

## 4. Store-wise Sales Analysis

| Store | Sales | Quantity |
|---|---:|---:|
| College Road Shop | ₹77,575 | 2,072 |
| Residential Colony Shop | ₹63,399 | 1,729 |
| **Total** | **₹1,40,974** | **3,801** |

College Road Shop generated higher sales than Residential Colony Shop.

The difference in sales between the two stores was ₹14,176.

## 5. Data Quality Investigation

The raw transaction records were investigated to identify duplicate uploads, legitimate similar purchases, missing reports and confirmed zero-sales records.

### 5.1 Duplicate Upload

One transaction was uploaded twice from two different spreadsheets.

- Transaction ID: `TX00259`
- Original Record: `R00259`
- Duplicate Record: `R01220`

The duplicate upload was identified and removed from the cleaned dataset to prevent double-counting.

### 5.2 Legitimate Similar Purchases

Two different customers purchased the same product and quantity.

- Transaction IDs: `TX01218` and `TX01219`
- Product: Whole-Wheat Bread
- Quantity: 3 each
- Customers: `CUST-SAME-01` and `CUST-SAME-02`

These were legitimate separate transactions and were retained in the cleaned dataset.

### 5.3 Missing Daily Report

- Date: 10 December 2026
- Store: College Road Shop
- Report Status: Missing
- Actual Transaction Sales: ₹4,453

The missing report was not treated as zero sales because the transaction records confirmed actual sales of ₹4,453.

### 5.4 Confirmed Zero-Sales Day

- Date: 7 December 2026
- Store: Residential Colony Shop
- Report Status: Received
- Reported Sales: ₹0
- Actual Sales: ₹0

This was identified as a confirmed zero-sales day.

A missing report and a confirmed zero-sales report were treated as two different situations.

## 6. Data Cleaning

The raw dataset was inspected and validated before cleaning.

The confirmed duplicate transaction upload was removed, while legitimate similar purchases were retained.

### Cleaning Results

| Description | Records |
|---|---:|
| Original Records | 1,177 |
| Duplicate Upload Removed | 1 |
| Cleaned Records | 1,176 |
| Unique Transaction IDs | 1,176 |

The cleaned dataset was saved as:

`data/cleaned/clean_sales_transactions.csv`

The cleaning process ensured that the final dataset did not contain the identified duplicate transaction upload.

## 7. Daily Report Reconciliation

Daily reports were compared with cleaned transaction records for both stores across the 14-day analysis period.

### Reconciliation Summary

- Total daily reports: 28
- Received reports: 27
- Missing reports: 1
- All 27 received reports matched the cleaned transaction totals.
- The confirmed zero-sales report was correctly identified.
- The missing report was not interpreted as zero sales.

The missing report was for College Road Shop on 10 December 2026, where actual transaction sales were ₹4,453.

No unexplained difference was found in the received reports.

## 8. College Event Order Investigation

A special college event order was identified in the transaction dataset.

| Detail | Result |
|---|---|
| Date | 9 December 2026 |
| Store | College Road Shop |
| Product | Milk Bread |
| Quantity | 120 packets |
| Sales | ₹4,800 |
| Event | Annual College Seminar |

The event order was separated from regular sales analysis to avoid treating a special bulk order as normal daily customer demand.

### Regular Sales Comparison

| Store | Regular Sales |
|---|---:|
| College Road Shop | ₹72,775 |
| Residential Colony Shop | ₹63,399 |
| **Total Regular Sales** | **₹1,36,174** |

College Road Shop still performed better after excluding the event order.

## 9. Whole-Wheat Bread Trend Analysis

Whole-Wheat Bread sales were compared across two weeks.

| Metric | Week 1 | Week 2 |
|---|---:|---:|
| Quantity | 364 | 373 |
| Sales | ₹19,810 | ₹20,405 |

### Findings

- Quantity increased by 9 packets.
- Sales increased by ₹595.
- Whole-Wheat Bread did not show a decline between these two weeks.

The available two-week records are not sufficient to identify a reliable long-term sales trend.

Longer-term historical records would be required for better trend analysis and demand forecasting.

## 10. Independent Verification of Final Sales Summary

An independent Python script, `independent_sales_verification.py`, was created to verify the final sales summary using the cleaned transaction dataset.

The script independently recalculated:

- Overall sales.
- Total quantity.
- Cleaned record count.
- Transaction uniqueness.
- Store-wise sales.

### Verification Results

| Verification | Expected Result | Actual Result | Status |
|---|---:|---:|---|
| Total Sales | ₹140,974 | ₹140,974 | Passed |
| Total Quantity | 3,801 | 3,801 | Passed |
| Cleaned Records | 1,176 | 1,176 | Passed |
| Unique Transactions | 1,176 | 1,176 | Passed |
| College Road Shop Sales | ₹77,575 | ₹77,575 | Passed |
| Residential Colony Shop Sales | ₹63,399 | ₹63,399 | Passed |

**All independent verification checks passed.**

The independent calculation confirms that the final sales summary matches the cleaned transaction records.

These checks validate the numerical accuracy and consistency of the cleaned transaction dataset.

## 11. Simulated Shop-Owner Questions and Scenario Tests

Four business questions were prepared and tested using the fictional business records.

**Note:** These are simulated shop-owner scenarios. They do not represent an actual interview with Nisha.

### Question 1: Should special college event orders be included in regular demand?

**Test Results:**

- Event quantity: 120 packets.
- Event sales: ₹4,800.
- Regular sales after excluding the event: ₹1,36,174.

**Decision:** Event orders should remain in overall sales reporting but be separated from regular demand analysis.

### Question 2: Should a missing daily report be treated as zero sales?

**Test Results:**

- Store: College Road Shop.
- Date: 10 December 2026.
- Report Status: Missing.
- Actual Transaction Sales: ₹4,453.

**Decision:** A missing report must not be treated as zero sales. The actual transaction records should be investigated before making business decisions.

### Question 3: Should similar purchases by different customers be deleted?

**Test Results:**

- Transaction IDs: TX01218 and TX01219.
- Product: Whole-Wheat Bread.
- Quantity: 3 packets each.
- Number of Transactions: 2.
- Different Customers: 2.

**Decision:** Both transactions are legitimate and should be retained.

### Question 4: Can we conclude that Whole-Wheat Bread sales are declining?

**Test Results:**

- Week 1 quantity: 364 packets.
- Week 2 quantity: 373 packets.
- Quantity difference: Increase of 9 packets.

**Decision:** The available two-week records do not support a decline. More historical data is needed for a reliable long-term conclusion.

**Final Scenario Test Result:** All four scenario tests passed.

## 12. Key Business Insights

1. College Road Shop generated higher sales than Residential Colony Shop.
2. Milk Bread was the best-selling product by quantity and sales.
3. Sweet Bun recorded the lowest quantity sold and sales.
4. A duplicate upload was identified and removed.
5. Similar purchases by different customers were legitimate and retained.
6. The missing daily report was distinguished from a confirmed zero-sales report.
7. The college event order was separated from regular customer demand.
8. Whole-Wheat Bread sales increased slightly in the second week.
9. Independent verification confirmed the final sales summary.
10. Simulated scenario tests supported the business decisions made during the investigation.

## 13. Recommendations

1. Maintain separate records for regular orders and special event orders.
2. Investigate missing daily reports before making sales decisions.
3. Monitor product-wise sales regularly.
4. Avoid deleting legitimate transactions just because their products and quantities are similar.
5. Use cleaned and validated data for future demand analysis.
6. Collect more historical sales data before making long-term inventory decisions.
7. Perform regular data-quality checks to identify duplicate uploads and missing information.

## 14. Conclusion

The L0 investigation established a more reliable understanding of the bakery's sales data.

Duplicate uploads were identified, legitimate transactions were preserved, daily reports were reconciled, and special event orders were separated from regular sales.

Independent verification confirmed that the final sales summary matched the cleaned transaction dataset.

Simulated shop-owner scenario tests also demonstrated how evidence-based decisions can improve business reporting and analysis.

The investigation produced useful business insights and established a reliable starting point for the next stages of RetailBrain AI.

---

**Project:** RetailBrain AI  
**Program:** AI Super 20  
**Level:** L0 – Data Understanding and Business Insights  
**Developer:** Amruthavalli Supriya

