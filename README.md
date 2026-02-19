# COVID-19 Global Tracker & Insights

**Project Overview**

This project analyzes the global impact of the COVID-19 pandemic using data from **Our World in Data (OWID)**. The goal is to track key metrics such as total cases, daily new cases, deaths, and vaccination progress across different countries and continents.

The project involves data extraction and cleaning using **Python (Pandas)**, followed by the creation of an interactive dashboard in **Power BI** for visual analysis.

---

## **Business Problem**

Global health organizations and governments need real-time insights to understand:
1.  **Spread Analysis**: Which regions are currently experiencing a surge in cases?
2.  **Vaccination Progress**: Which countries are leading in vaccination rates, and is there a correlation with lower death rates?
3.  **Trend Monitoring**: Are daily cases increasing or decreasing globally?

This dashboard answers these questions by visualizing the data over time and by geography.

---

## **Tools & Technologies**

*   **Python**: Data Extraction, Cleaning, and Preprocessing (Pandas, NumPy).
*   **Power BI**: Interactive Dashboard, Data Visualization, DAX Measures.
*   **Data Source**: [Our World in Data (OWID)](https://github.com/owid/covid-19-data/tree/master/public/data) - `owid-covid-data.csv`.

---

## **Project Structure**

```
covid-tracker/
├── data/
│   ├── covid_data_cleaned.csv  # Final dataset for Power BI
│   └── owid-covid-data.csv     # Raw data (downloaded by script)
├── src/
│   └── process_data.py         # Python script to fetch & clean data
├── POWER_BI_INSTRUCTIONS.md    # Step-by-step guide to build the dashboard
├── requirements.txt            # Python dependencies
└── README.md                   # Project documentation
```

---

## **How to Run the Project**

### **1. Setup Environment**

Ensure you have Python installed. Clone this repository and install the required libraries:

```bash
pip install -r requirements.txt
```

### **2. Run Data Processing Script**

Execute the Python script to fetch the latest data from Our World in Data and clean it:

```bash
python src/process_data.py
```

*Note: The script requires an internet connection to download the ~50MB dataset. If the download fails, you can manually download `owid-covid-data.csv` from [here](https://covid.ourworldindata.org/data/owid-covid-data.csv) and place it in the `data/` folder.*

### **3. Build the Dashboard**

Open **Power BI Desktop** and follow the detailed instructions in `POWER_BI_INSTRUCTIONS.md` to create your visualizations using the generated `data/covid_data_cleaned.csv`.

---

## **Key Insights (Example)**

*   **Global Trends**: Daily new cases peaked in multiple waves, often aligning with new variants (e.g., Delta, Omicron).
*   **Vaccination Impact**: Countries with higher vaccination rates generally show a decoupled trend between cases and deaths (i.e., high cases but lower mortality).
*   **Regional Disparities**: High-income countries reached >70% vaccination rates faster than low-income regions.

---

## **Future Improvements**

*   Automate the data refresh using Power BI Service.
*   Integrate additional datasets like **Government Stringency Index** to analyze policy effectiveness.
*   Forecast future trends using Python's `prophet` library.

---

**Author**: [Your Name]
**Date**: 2024
