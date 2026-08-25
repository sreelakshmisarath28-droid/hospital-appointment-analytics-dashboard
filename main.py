"""
Hospital Appointment System -- Business Analytics Dashboard
============================================================
Author  : Sreelakshmi Suresh
Tools   : Python, SQL, SQLite, Pandas, Matplotlib, ReportLab
GitHub  : github.com/sreelakshmisarath28-droid
"""
from generate_data   import generate_data
from analysis        import kpi_summary, appointments_by_department, doctor_performance
from dashboard       import make_dashboard
from generate_report import generate_report

def main():
    print("=" * 60)
    print("  HOSPITAL APPOINTMENT SYSTEM -- BUSINESS ANALYTICS")
    print("=" * 60)

    print("\n[1/4] Generating hospital appointment data...")
    generate_data()

    print("\n[2/4] Running KPI analysis queries...")
    kpi = kpi_summary().iloc[0]
    print(f"      Total Appointments : {kpi['Total_Appointments']:,}")
    print(f"      Unique Patients    : {kpi['Unique_Patients']:,}")
    print(f"      Total Revenue      : EUR {kpi['Total_Revenue']:,.2f}")
    print(f"      Avg Wait Time      : {kpi['Avg_Wait_Time']} minutes")
    print(f"      Completion Rate    : {kpi['Completion_Rate']}%")
    print(f"      No-Show Rate       : {kpi['NoShow_Rate']}%")

    print("\n[3/4] Generating Business Analytics Dashboard...")
    dash = make_dashboard()
    print(f"      Saved: {dash}")

    print("\n[4/4] Generating PDF Stakeholder Report...")
    pdf = generate_report()
    print(f"      Saved: {pdf}")

    print("\n" + "=" * 60)
    print("  ALL DONE! Check the reports/ folder.")
    print("=" * 60)

if __name__ == '__main__':
    main()
