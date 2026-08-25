import sqlite3
import pandas as pd
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH  = os.path.join(BASE_DIR, 'hospital_analytics.db')

def get_conn():
    conn = sqlite3.connect(DB_PATH)
    return conn

def kpi_summary():
    conn = get_conn()
    df = pd.read_sql_query("""
        SELECT
            COUNT(APPOINTMENT_ID) AS Total_Appointments,
            COUNT(DISTINCT PATIENT_NAME) AS Unique_Patients,
            ROUND(SUM(REVENUE),2) AS Total_Revenue,
            ROUND(AVG(WAIT_TIME_MINS),1) AS Avg_Wait_Time,
            ROUND(100.0*SUM(CASE WHEN STATUS='Confirmed' THEN 1 ELSE 0 END)/COUNT(*),1) AS Completion_Rate,
            ROUND(100.0*SUM(CASE WHEN STATUS='Cancelled' THEN 1 ELSE 0 END)/COUNT(*),1) AS Cancellation_Rate,
            ROUND(100.0*SUM(CASE WHEN STATUS='No-Show' THEN 1 ELSE 0 END)/COUNT(*),1) AS NoShow_Rate
        FROM Appointments""", conn)
    conn.close()
    return df

def appointments_by_department():
    conn = get_conn()
    df = pd.read_sql_query("""
        SELECT DEPARTMENT,
               COUNT(APPOINTMENT_ID) AS Total_Appointments,
               SUM(CASE WHEN STATUS='Confirmed' THEN 1 ELSE 0 END) AS Confirmed,
               ROUND(SUM(REVENUE),2) AS Revenue,
               ROUND(AVG(WAIT_TIME_MINS),1) AS Avg_Wait_Mins
        FROM Appointments
        GROUP BY DEPARTMENT ORDER BY Total_Appointments DESC""", conn)
    conn.close()
    return df

def doctor_performance():
    conn = get_conn()
    df = pd.read_sql_query("""
        SELECT DOCTOR_NAME, DEPARTMENT,
               COUNT(APPOINTMENT_ID) AS Total_Appointments,
               SUM(CASE WHEN STATUS='Confirmed' THEN 1 ELSE 0 END) AS Confirmed,
               ROUND(SUM(REVENUE),2) AS Revenue,
               ROUND(AVG(WAIT_TIME_MINS),1) AS Avg_Wait
        FROM Appointments
        GROUP BY DOCTOR_NAME, DEPARTMENT
        ORDER BY Revenue DESC""", conn)
    conn.close()
    return df

def monthly_appointments():
    conn = get_conn()
    df = pd.read_sql_query("""
        SELECT SUBSTR(APPOINTMENT_DATE,1,7) AS Month,
               COUNT(APPOINTMENT_ID) AS Appointments,
               ROUND(SUM(REVENUE),2) AS Revenue
        FROM Appointments
        WHERE STATUS='Confirmed'
        GROUP BY Month ORDER BY Month""", conn)
    conn.close()
    return df

def patient_demographics():
    conn = get_conn()
    df = pd.read_sql_query("""
        SELECT GENDER, COUNT(*) AS Count,
               ROUND(AVG(AGE),1) AS Avg_Age
        FROM Appointments
        GROUP BY GENDER""", conn)
    conn.close()
    return df

def age_groups():
    conn = get_conn()
    df = pd.read_sql_query("""
        SELECT
            CASE
                WHEN AGE < 18 THEN 'Under 18'
                WHEN AGE BETWEEN 18 AND 35 THEN '18-35'
                WHEN AGE BETWEEN 36 AND 55 THEN '36-55'
                WHEN AGE BETWEEN 56 AND 70 THEN '56-70'
                ELSE 'Over 70'
            END AS Age_Group,
            COUNT(*) AS Count
        FROM Appointments
        GROUP BY Age_Group ORDER BY Count DESC""", conn)
    conn.close()
    return df

def appointment_status():
    conn = get_conn()
    df = pd.read_sql_query("""
        SELECT STATUS, COUNT(*) AS Count
        FROM Appointments GROUP BY STATUS ORDER BY Count DESC""", conn)
    conn.close()
    return df

def top_symptoms():
    conn = get_conn()
    df = pd.read_sql_query("""
        SELECT SYMPTOMS, COUNT(*) AS Count
        FROM Appointments
        GROUP BY SYMPTOMS ORDER BY Count DESC LIMIT 10""", conn)
    conn.close()
    return df

if __name__=='__main__':
    print("=== KPI SUMMARY ===")
    print(kpi_summary().to_string(index=False))
    print("\n=== BY DEPARTMENT ===")
    print(appointments_by_department().to_string(index=False))
