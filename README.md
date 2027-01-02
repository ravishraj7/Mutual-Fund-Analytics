# 📊 Mutual Fund Analytics

## 🚀 Live Dashboard

Explore the deployed Mutual Fund Analytics dashboard here:

[Open Mutual Fund Analytics Dashboard](https://mutual-fund-analytics-tpbfra5i2sfw7sqrggbren.streamlit.app/)

## About the Project

Mutual Fund Analytics is a Data Science project that focuses on analysing mutual fund data and understanding how different funds perform. The project uses real-world-style financial datasets to explore fund returns, compare performance, study risk, and find useful insights.

The main aim is to make mutual fund information easier to understand through data analysis, visualisations, and an interactive dashboard.

## What I Have Done

- Collected and loaded mutual fund datasets for analysis.
- Cleaned the datasets and performed data quality checks.
- Explored the data using Python, Pandas, and NumPy.
- Analysed mutual fund returns over different periods.
- Compared the performance of different mutual fund schemes.
- Studied risk categories and the relationship between risk and returns.
- Calculated risk-related metrics such as Sharpe Ratio, Value at Risk (VaR), and Conditional Value at Risk (CVaR).
- Created charts and visualisations to understand fund performance.
- Prepared a list of top-performing mutual funds based on returns.
- Developed an interactive dashboard using Streamlit.
- Added fund recommendations based on selected risk preferences.
- Included performance summaries and risk analysis in the dashboard.

## Key Features

- **Fund Performance Analysis:** Compare mutual funds based on their historical returns.
- **Risk Analysis:** Understand fund risk using different risk measures.
- **Fund Recommendations:** Explore fund suggestions based on risk preference.
- **Data Visualisation:** View important findings through charts and graphs.
- **Interactive Dashboard:** Explore the analysis through a Streamlit application.
- **Performance Summary:** Get a quick overview of important fund performance metrics.

## Tools and Technologies

- Python
- Pandas and NumPy
- Matplotlib and Seaborn
- SQL and SQLite
- Jupyter Notebook
- Streamlit
- Git and GitHub

## Project Structure

```text
Mutual-Fund-Analytics/
│
├── dashboard/
│   └── app.py
│
├── data/
│   ├── raw/
│   └── processed/
│
├── notebooks/
│   ├── 01_data_exploration.ipynb
│   ├── 02_EDA_Analysis.ipynb
│   └── Advanced_Analytics.ipynb
│
├── reports/
│   ├── final_report.md
│   ├── data_quality_summary.md
│   ├── fund_recommendations.csv
│   └── visualisation files
│
├── sql/
│
├── data_cleaning.py
├── data_ingestion.py
├── recommender.py
├── requirements.txt
└── README.md
```

## How to Run the Dashboard

**1. Install the required libraries**

```bash
pip install -r requirements.txt
```

**2. Start the Streamlit dashboard**

```bash
streamlit run dashboard/app.py
```

The dashboard will open in your browser. If it does not open automatically, use the local URL shown in the terminal.

## Final Project Documentation

The main project analysis and documentation have been completed. The final report covers the work carried out, analytical methods, important findings, and project results.

📄 [View the Final Project Report](reports/final_report.md)

## Project Objective

Through this project, I wanted to improve my practical knowledge of Python, SQL, data analysis, and visualisation by working with mutual fund data. It has also helped me understand how financial data can be analysed and presented in a simple and useful way.

Thanks for checking out my project! 😊

## Run the complete data pipeline

From the project root, install the project dependencies and run:

```bash
pip install -r requirements.txt
python run_pipeline.py
```

The pipeline runs data cleaning, creates the SQLite schema, and loads the cleaned datasets.
To open the dashboard separately:

```bash
streamlit run dashboard/app.py
```

## Final deliverables

- `Mutual_Fund_Analytics_Final_Report.pdf` — final project report
- `Bluestock_MF_Presentation.pptx` — 12-slide project presentation
