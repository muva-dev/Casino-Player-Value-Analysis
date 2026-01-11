# Casino Player Value & Promotion Analysis
## Business Objective
To identify high-value customer segments and model promotion effectiveness using transaction data.

## Data Source & Tools
- **Dataset:** UCI Online Retail Dataset (modeled as casino transactions)
- **Tools:** Python (Pandas), SQL, Tableau

## Process
1.  **Data Cleaning:** Handled missing CustomerIDs, calculated total spend, filtered invalid entries.
2.  **RFM Analysis:** Engineered Recency, Frequency, Monetary Value features for each customer.
3.  **Customer Segmentation:** Used RFM scores to segment players into High, Medium, and Low-value tiers.
4.  **Visualization:** Built an interactive Tableau dashboard to explore the segments.

## Key Findings
- **The top 15% of customers (High-Value Tier) generated approximately 70% of the total revenue.**
- High-Value customers transact 5x more frequently than Low-Value customers.
- A targeted promotion reactivating "Medium-Value" customers with good frequency but recent inactivity could yield high ROI.

## How to Use
1.  Clone this repo.
2.  Run the Jupyter Notebook `player_analysis.ipynb` to generate the analysis.
3.  View the interactive dashboard on Tableau Public: [Link Here]

## Files
- `player_analysis.ipynb` - Full analysis code
- `online_retail.csv` - Original dataset
- `README.md` - This file