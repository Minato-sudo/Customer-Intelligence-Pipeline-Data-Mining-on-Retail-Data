# Customer Intelligence Pipeline: Data Mining on Retail Data

This repository contains a full **Data Mining Pipeline** designed to uncover customer behavior patterns, segment users, and predict churn for a UK-based online gift retailer. The pipeline spans three primary data mining techniques: **FP-Growth**, **Class Association Rules (CARs)**, and **Sequential Pattern Mining**.

This project was developed for **DS-3002 Data Mining** based on the UCI Online Retail II dataset.

## 🎯 Project Objectives
The goal of this analysis is to answer: *"We know what customers buy. What we don't know is how they buy — the journey from first purchase to loyal customer, and the warning signs before they churn. Can you find those patterns?"*

The pipeline is natively divided into four chronological phases:
1. **Data Preprocessing:** Cleaning million-row invoice data, handling cancellations, and restructuring data temporally.
2. **Co-Purchase Mining (FP-Growth):** Discovering frequent itemsets for product bundling and cross-selling.
3. **Customer Segmentation (CARs):** Using RFM (Recency, Frequency, Monetary) to cluster users into Champion, At-Risk, and One-and-Done segments, and classifying new users.
4. **Sequential Pattern Mining (GSP / PrefixSpan):** Tracing chronological shopping behaviors across 7 product categories to generate early-warning churn trigger rules.

## 📊 Dataset
**UCI Online Retail II Dataset**
- **Size:** ~1 Million rows (2009-2011)
- **Format:** Excel (`.xlsx`)
- **Key Features:** Invoice, StockCode, Description, Quantity, InvoiceDate, Price, CustomerID, Country.
- **Source:** [UCI Machine Learning Repository](https://archive.ics.uci.edu/dataset/502/online+retail+ii)

## 🛠️ Required Technologies & Libraries
- Python 3.8+
- Jupyter Notebook / IPython
- `pandas` (Data manipulation)
- `mlxtend` (FP-Growth and Association Rules)
- `prefixspan` (Sequential Pattern Mining)
- `openpyxl` (Memory-efficient Excel loading)

## 🚀 Execution & Setup
To run the automated pipeline:

1. Clone this repository to your local machine.
2. Place the dataset `online_retail_II.xlsx` into the root directory.
3. Install dependencies:
   ```bash
   pip install pandas openpyxl mlxtend prefixspan scikit-learn matplotlib seaborn
   ```
4. Run the Jupyter Notebook:
   ```bash
   jupyter notebook retail_intelligence_pipeline.ipynb
   ```
> Alternatively, you can view the pre-executed notebook `retail_intelligence_pipeline.ipynb` to see the complete outputs, metrics, algorithms, and visualizations without running the computationally heavy models yourself.

## 📝 Key Findings
- **FP-Growth:** Processed 33,541 invoices to generate 221 frequent itemsets, recommending extremely high-lift product bundles (e.g., 14x lift for matching ceramic trinket boxes).
- **CAR Segmentation:** Mapped the 5,350 unique customers into Champion (11.6%), At-Risk (69.0%), and One-and-Done (19.4%) segments using data-driven quartile RFM thresholds.
- **Sequential Mining:** Constructed a custom 7-category taxonomy to map 80% of all items. Discovered powerful early-warning churn triggers (e.g., heavily diverse 6+ category sequential buying) signaling an at-risk "one-off" holiday shopper behavior with up to ~21.8% confidence.

## 📄 License
The dataset belongs to the public UCI Machine Learning Repository. Code in this repository is open-sourced for educational purposes.
