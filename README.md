## Project Overview

This repository contains a customer analytics pipeline built on an e-commerce transaction dataset. It uses PostgreSQL data loading, RFM-based churn modeling with a Random Forest classifier, and BG/NBD lifetime value modeling to segment customers into risk groups:
- 'Champion'
- 'Loyal'
- 'Risk'
- 'Lost Cause'

## Repository Structure

- `database.sql` - PostgreSQL dump that defines the `online_retail` table and sample data.
- `queries/online_retail_cleardata.sql` - SQL query that filters clean retail transactions.
- `preprocessing/clear_data.py` - Loads raw data from PostgreSQL, applies cleaning filters, and defines the cutoff date.
- `preprocessing/prepare_bgnbd_dataset.py` - Builds BG/NBD input data for customer purchase frequency modeling.
- `preprocessing/prepare_rfm_dataset.py` - Builds RFM features and churn target labels.
- `src/bg_nbd.py` — Fits the BG/NBD model and predicts purchase probability for the next 30 days.
- `src/randomforest.py` - Trains a Random Forest churn model and computes churn probability.
- `src/main.py` — Merges model outputs and segments customers by churn risk and purchase activity.


## Table

- `invoiceno`
- `stockcode`
- `description`
- `quantity`
- `unitprice`
- `customerid`
- `country`
- `invoicedate`

## Requirements

Install Python packages before running the project. 
The code also depends on a PostgreSQL database accessible via environment variables.
Create a `.env` file in the project root.

## How to Run

Run the main pipeline from the repository root:

```bash
python -m src.main
```