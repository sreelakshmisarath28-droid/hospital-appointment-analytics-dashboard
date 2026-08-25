import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.gridspec import GridSpec
import os
from analysis import (kpi_summary, appointments_by_department, doctor_performance,
                      monthly_appointments, patient_demographics,
                      age_groups, appointment_status, top_symptoms)

BASE_DIR    = os.path.dirname(os.path.abspath(__file__))
REPORTS_DIR = os.path.join(BASE_DIR, 'reports')
os.makedirs(REPORTS_DIR, exist_ok=True)

# Green & White medical theme
PRIMARY  = '#1b5e20'
SEC      = '#2e7d32'
LIGHT    = '#a5d6a7'
ACCENT   = '#0d3b0f'
BG       = '#f1f8e9'
WHITE    = '#ffffff'
GRAY     = '#546e7a'
COLORS   = ['#1b5e20','#2e7d32','#388e3c','#43a047','#66bb6a','#a5d6a7','#c8e6c9']

def make_dashboard():
    kpi  = kpi_summary().iloc[0]
    dept = appointments_by_department()
    doc  = doctor_performance()
    mrev = monthly_appointments()
    demo = patient_demographics()
    ages = age_groups()
    stat = appointment_status()
    symp = top_symptoms()

    fig = plt.figure(figsize=(24, 30), facecolor=BG)
    fig.suptitle('Hospital Appointment System — Business Analytics Dashboard',
                 fontsize=26, fontweight='bold', color=ACCENT, y=0.99)
    fig.text(0.5, 0.975, 'KPI Report | 2024 | Prepared by: Sreelakshmi Suresh | Tools: Python, SQL, Matplotlib',
             ha='center', fontsize=11, color=GRAY)

    gs = GridSpec(6, 3, figure=fig, hspace=0.55, wspace=0.35,
                  top=0.965, bottom=0.02, left=0.05, right=0.97)

    # ---- KPI Cards Row 1 ----
    kpi_data = [
        ('Total Appointments', f"{kpi['Total_Appointments']:,}",       '📅'),
        ('Unique Patients',    f"{kpi['Unique_Patients']:,}",           '👥'),
        ('Total Revenue',      f"EUR {kpi['Total_Revenue']:,.0f}",      '💰'),
        ('Avg Wait Time',      f"{kpi['Avg_Wait_Time']} mins",          '⏱️'),
        ('Completion Rate',    f"{kpi['Completion_Rate']}%",            '✅'),
        ('No-Show Rate',       f"{kpi['NoShow_Rate']}%",                '❌'),
    ]
    for i, (label, value, _) in enumerate(kpi_data):
        r = 0 if i < 3 else 1
        c = i % 3
        ax = fig.add_subplot(gs[r, c])
        ax.set_facecolor(PRIMARY if i < 3 else SEC)
        ax.set_xticks([]); ax.set_yticks([])
        for s in ax.spines.values(): s.set_visible(False)
        ax.text(0.5, 0.62, value, ha='center', va='center',
                fontsize=22, fontweight='bold', color=WHITE, transform=ax.transAxes)
        ax.text(0.5, 0.25, label, ha='center', va='center',
                fontsize=11, color=WHITE, transform=ax.transAxes)

    # ---- Monthly Trend ----
    ax1 = fig.add_subplot(gs[2, :2])
    ax1.set_facecolor(WHITE)
    ax1.plot(mrev['Month'], mrev['Revenue'], color=PRIMARY,
             linewidth=2.5, marker='o', markersize=7, markerfacecolor=ACCENT)
    ax1.fill_between(range(len(mrev)), mrev['Revenue'], alpha=0.15, color=SEC)
    ax1.set_xticks(range(len(mrev)))
    ax1.set_xticklabels(mrev['Month'], rotation=45, ha='right', fontsize=9)
    ax1.set_title('Monthly Revenue Trend (EUR)', fontsize=13, fontweight='bold', color=ACCENT, pad=10)
    ax1.set_ylabel('Revenue (EUR)', fontsize=10, color=GRAY)
    ax1.yaxis.set_major_formatter(plt.FuncFormatter(lambda x,_: f'EUR {x:,.0f}'))
    ax1.grid(axis='y', linestyle='--', alpha=0.4)
    ax1.spines['top'].set_visible(False); ax1.spines['right'].set_visible(False)

    # ---- Status Pie ----
    ax2 = fig.add_subplot(gs[2, 2])
    ax2.set_facecolor(WHITE)
    wedges, texts, autotexts = ax2.pie(
        stat['Count'], labels=stat['STATUS'],
        autopct='%1.1f%%', colors=[PRIMARY, LIGHT, GRAY],
        startangle=90, pctdistance=0.75, textprops={'fontsize':9})
    for at in autotexts: at.set_color(WHITE); at.set_fontweight('bold')
    ax2.set_title('Appointment Status Breakdown', fontsize=13, fontweight='bold', color=ACCENT, pad=10)

    # ---- Appointments by Department ----
    ax3 = fig.add_subplot(gs[3, :2])
    ax3.set_facecolor(WHITE)
    bars = ax3.barh(dept['DEPARTMENT'], dept['Total_Appointments'],
                    color=COLORS[:len(dept)], edgecolor='white', height=0.6)
    for bar, val in zip(bars, dept['Total_Appointments']):
        ax3.text(bar.get_width()+3, bar.get_y()+bar.get_height()/2,
                 str(int(val)), va='center', fontsize=9, color=ACCENT)
    ax3.set_title('Total Appointments by Department', fontsize=13, fontweight='bold', color=ACCENT, pad=10)
    ax3.set_xlabel('Number of Appointments', fontsize=10, color=GRAY)
    ax3.invert_yaxis()
    ax3.spines['top'].set_visible(False); ax3.spines['right'].set_visible(False)
    ax3.grid(axis='x', linestyle='--', alpha=0.4)

    # ---- Gender Distribution ----
    ax4 = fig.add_subplot(gs[3, 2])
    ax4.set_facecolor(WHITE)
    ax4.bar(demo['GENDER'], demo['Count'], color=[PRIMARY, LIGHT],
            edgecolor='white', width=0.5)
    for i, (_, row) in enumerate(demo.iterrows()):
        ax4.text(i, row['Count']+10, str(int(row['Count'])),
                 ha='center', fontsize=11, fontweight='bold', color=ACCENT)
    ax4.set_title('Patient Gender Distribution', fontsize=13, fontweight='bold', color=ACCENT, pad=10)
    ax4.set_ylabel('Number of Patients', fontsize=10, color=GRAY)
    ax4.spines['top'].set_visible(False); ax4.spines['right'].set_visible(False)
    ax4.grid(axis='y', linestyle='--', alpha=0.4)

    # ---- Age Group Distribution ----
    ax5 = fig.add_subplot(gs[4, :2])
    ax5.set_facecolor(WHITE)
    order = ['Under 18','18-35','36-55','56-70','Over 70']
    ages_sorted = ages.set_index('Age_Group').reindex(order).reset_index().dropna()
    ax5.bar(ages_sorted['Age_Group'], ages_sorted['Count'],
            color=COLORS[:len(ages_sorted)], edgecolor='white', width=0.6)
    for i, (_, row) in enumerate(ages_sorted.iterrows()):
        ax5.text(i, row['Count']+5, str(int(row['Count'])),
                 ha='center', fontsize=10, fontweight='bold', color=ACCENT)
    ax5.set_title('Patient Age Group Distribution', fontsize=13, fontweight='bold', color=ACCENT, pad=10)
    ax5.set_ylabel('Number of Patients', fontsize=10, color=GRAY)
    ax5.spines['top'].set_visible(False); ax5.spines['right'].set_visible(False)
    ax5.grid(axis='y', linestyle='--', alpha=0.4)

    # ---- Top Symptoms ----
    ax6 = fig.add_subplot(gs[4, 2])
    ax6.set_facecolor(WHITE)
    ax6.barh(symp['SYMPTOMS'], symp['Count'],
             color=COLORS[:len(symp)], edgecolor='white', height=0.6)
    ax6.invert_yaxis()
    ax6.set_title('Top 10 Symptoms', fontsize=13, fontweight='bold', color=ACCENT, pad=10)
    ax6.set_xlabel('Count', fontsize=10, color=GRAY)
    ax6.spines['top'].set_visible(False); ax6.spines['right'].set_visible(False)
    ax6.grid(axis='x', linestyle='--', alpha=0.4)

    # ---- Doctor Performance ----
    ax7 = fig.add_subplot(gs[5, :])
    ax7.set_facecolor(WHITE)
    doc_top = doc.head(14)
    doc_names = [d[:20] for d in doc_top['DOCTOR_NAME']]
    bars2 = ax7.bar(range(len(doc_top)), doc_top['Revenue'],
                    color=COLORS[:len(doc_top)]+COLORS, edgecolor='white', width=0.65)
    ax7.set_xticks(range(len(doc_top)))
    ax7.set_xticklabels(doc_names, rotation=30, ha='right', fontsize=9)
    for bar, val in zip(bars2, doc_top['Revenue']):
        ax7.text(bar.get_x()+bar.get_width()/2, bar.get_height()+50,
                 f'EUR {val:,.0f}', ha='center', fontsize=8, color=ACCENT, fontweight='bold')
    ax7.set_title('Doctor Performance by Revenue (EUR)', fontsize=13, fontweight='bold', color=ACCENT, pad=10)
    ax7.set_ylabel('Revenue (EUR)', fontsize=10, color=GRAY)
    ax7.yaxis.set_major_formatter(plt.FuncFormatter(lambda x,_: f'EUR {x:,.0f}'))
    ax7.spines['top'].set_visible(False); ax7.spines['right'].set_visible(False)
    ax7.grid(axis='y', linestyle='--', alpha=0.4)

    path = os.path.join(REPORTS_DIR, 'hospital_dashboard.png')
    plt.savefig(path, dpi=150, bbox_inches='tight', facecolor=BG)
    plt.close()
    print(f"Dashboard saved: {path}")
    return path

if __name__=='__main__':
    make_dashboard()
