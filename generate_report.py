from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer, Image
from reportlab.lib.units import inch
from datetime import datetime
import os
from analysis import kpi_summary, appointments_by_department, doctor_performance, monthly_appointments

BASE_DIR    = os.path.dirname(os.path.abspath(__file__))
REPORTS_DIR = os.path.join(BASE_DIR, 'reports')
GREEN       = colors.HexColor('#1b5e20')
LIGHTGREEN  = colors.HexColor('#e8f5e9')
WHITE       = colors.white

def generate_report():
    os.makedirs(REPORTS_DIR, exist_ok=True)
    path = os.path.join(REPORTS_DIR, 'hospital_report.pdf')
    doc  = SimpleDocTemplate(path, pagesize=A4,
                             rightMargin=40, leftMargin=40,
                             topMargin=40, bottomMargin=40)
    styles   = getSampleStyleSheet()
    elements = []

    title_s = ParagraphStyle('T', parent=styles['Title'], fontSize=20,
                              textColor=GREEN, spaceAfter=4, alignment=1)
    sub_s   = ParagraphStyle('S', parent=styles['Normal'], fontSize=11,
                              textColor=colors.HexColor('#2e7d32'), spaceAfter=2, alignment=1)
    head_s  = ParagraphStyle('H', parent=styles['Heading2'], fontSize=13,
                              textColor=GREEN, spaceAfter=6)
    date_s  = ParagraphStyle('D', parent=styles['Normal'], fontSize=9,
                              textColor=colors.grey, alignment=1)

    elements.append(Paragraph("Hospital Appointment System", title_s))
    elements.append(Paragraph("Business Analytics Report | 2024", sub_s))
    elements.append(Paragraph(f"Prepared by: Sreelakshmi Suresh | {datetime.now().strftime('%d %B %Y')}", date_s))
    elements.append(Spacer(1, 0.2*inch))

    img_path = os.path.join(REPORTS_DIR, 'hospital_dashboard.png')
    if os.path.exists(img_path):
        elements.append(Image(img_path, width=7*inch, height=9.5*inch))
        elements.append(Spacer(1, 0.2*inch))

    elements.append(Paragraph("Executive KPI Summary", head_s))
    kpi = kpi_summary().iloc[0]
    kpi_data = [
        ['KPI Metric','Value'],
        ['Total Appointments', f"{kpi['Total_Appointments']:,}"],
        ['Unique Patients', f"{kpi['Unique_Patients']:,}"],
        ['Total Revenue', f"EUR {kpi['Total_Revenue']:,.2f}"],
        ['Avg Wait Time', f"{kpi['Avg_Wait_Time']} minutes"],
        ['Appointment Completion Rate', f"{kpi['Completion_Rate']}%"],
        ['Cancellation Rate', f"{kpi['Cancellation_Rate']}%"],
        ['No-Show Rate', f"{kpi['NoShow_Rate']}%"],
    ]
    t = Table(kpi_data, colWidths=[3.5*inch, 3*inch])
    t.setStyle(TableStyle([
        ('BACKGROUND',(0,0),(-1,0),GREEN),('TEXTCOLOR',(0,0),(-1,0),WHITE),
        ('FONTNAME',(0,0),(-1,0),'Helvetica-Bold'),('FONTSIZE',(0,0),(-1,-1),10),
        ('ALIGN',(0,0),(-1,-1),'CENTER'),
        ('ROWBACKGROUNDS',(0,1),(-1,-1),[LIGHTGREEN,WHITE]),
        ('GRID',(0,0),(-1,-1),0.5,colors.HexColor('#a5d6a7')),
        ('TOPPADDING',(0,0),(-1,-1),5),('BOTTOMPADDING',(0,0),(-1,-1),5),
    ]))
    elements.append(t)
    elements.append(Spacer(1, 0.2*inch))

    elements.append(Paragraph("Appointments by Department", head_s))
    dept = appointments_by_department()
    dept_data = [['Department','Total','Confirmed','Revenue (EUR)','Avg Wait']]
    for _,row in dept.iterrows():
        dept_data.append([row['DEPARTMENT'],str(int(row['Total_Appointments'])),
                          str(int(row['Confirmed'])),f"EUR {row['Revenue']:,.2f}",
                          f"{row['Avg_Wait_Mins']} min"])
    t2 = Table(dept_data, colWidths=[1.8*inch,1.2*inch,1.2*inch,1.8*inch,1.2*inch])
    t2.setStyle(TableStyle([
        ('BACKGROUND',(0,0),(-1,0),GREEN),('TEXTCOLOR',(0,0),(-1,0),WHITE),
        ('FONTNAME',(0,0),(-1,0),'Helvetica-Bold'),('FONTSIZE',(0,0),(-1,-1),9),
        ('ALIGN',(0,0),(-1,-1),'CENTER'),
        ('ROWBACKGROUNDS',(0,1),(-1,-1),[LIGHTGREEN,WHITE]),
        ('GRID',(0,0),(-1,-1),0.5,colors.HexColor('#a5d6a7')),
        ('TOPPADDING',(0,0),(-1,-1),4),('BOTTOMPADDING',(0,0),(-1,-1),4),
    ]))
    elements.append(t2)
    elements.append(Spacer(1, 0.2*inch))

    elements.append(Paragraph("Doctor Performance Report", head_s))
    doc_df = doctor_performance()
    doc_data = [['Doctor','Department','Appointments','Revenue (EUR)','Avg Wait']]
    for _,row in doc_df.iterrows():
        doc_data.append([row['DOCTOR_NAME'],row['DEPARTMENT'],
                         str(int(row['Total_Appointments'])),
                         f"EUR {row['Revenue']:,.2f}",f"{row['Avg_Wait']} min"])
    t3 = Table(doc_data, colWidths=[1.8*inch,1.3*inch,1.2*inch,1.7*inch,1.2*inch])
    t3.setStyle(TableStyle([
        ('BACKGROUND',(0,0),(-1,0),GREEN),('TEXTCOLOR',(0,0),(-1,0),WHITE),
        ('FONTNAME',(0,0),(-1,0),'Helvetica-Bold'),('FONTSIZE',(0,0),(-1,-1),9),
        ('ALIGN',(0,0),(-1,-1),'CENTER'),
        ('ROWBACKGROUNDS',(0,1),(-1,-1),[LIGHTGREEN,WHITE]),
        ('GRID',(0,0),(-1,-1),0.5,colors.HexColor('#a5d6a7')),
        ('TOPPADDING',(0,0),(-1,-1),4),('BOTTOMPADDING',(0,0),(-1,-1),4),
    ]))
    elements.append(t3)
    elements.append(Spacer(1, 0.15*inch))
    elements.append(Paragraph("--- End of Report ---",
                               ParagraphStyle('E', parent=styles['Normal'],
                                              fontSize=9, textColor=colors.grey, alignment=1)))
    doc.build(elements)
    print(f"PDF Report saved: {path}")
    return path

if __name__=='__main__':
    generate_report()
