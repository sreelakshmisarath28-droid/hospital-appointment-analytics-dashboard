# 🏥 Hospital Appointment System — Business Analytics Dashboard

A Business Analyst portfolio project built with **Python, SQL, SQLite, Pandas, and Matplotlib** to analyse hospital appointment data and generate a professional KPI dashboard and PDF stakeholder report.

---

## Features

- Generates 2,000 realistic hospital appointment records
- Stores and queries data using SQLite and SQL
- Calculates 7 key hospital business KPIs
- Power BI style multi-chart dashboard (Green & White medical theme)
- Full PDF stakeholder report with tables and charts
- Covers: Appointment Trends, Doctor Performance, Department Analysis, Patient Demographics

---

## KPIs Tracked

| KPI | Description |
|---|---|
| Total Appointments | Count of all appointments |
| Unique Patients | Number of distinct patients |
| Total Revenue | Sum of all confirmed consultation fees |
| Avg Wait Time | Average patient wait time in minutes |
| Completion Rate | Percentage of confirmed appointments |
| Cancellation Rate | Percentage of cancelled appointments |
| No-Show Rate | Percentage of no-show appointments |

---

## Dashboard Charts

- Monthly Revenue Trend
- Appointment Status Breakdown (pie)
- Appointments by Department
- Doctor Performance by Revenue
- Patient Gender Distribution
- Patient Age Group Distribution
- Top 10 Symptoms

---

## Project Structure

```
hospital-appointment-analytics/
├── main.py              # Run this
├── generate_data.py     # Creates SQLite database
├── analysis.py          # SQL KPI queries using Pandas
├── dashboard.py         # Dashboard chart generator
├── generate_report.py   # PDF report generator
├── requirements.txt     # Dependencies
└── reports/
    ├── hospital_dashboard.png
    └── hospital_report.pdf
```

---

## How to Run

```bash
pip install -r requirements.txt
python main.py
```

---

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core language |
| SQL / SQLite | Data storage and KPI queries |
| Pandas | Data manipulation |
| Matplotlib | Dashboard charts |
| ReportLab | PDF report |
| Git | Version control |

---

## Duration
2025 -- Present | Solo Developer | Business Analyst Portfolio Project
