import sqlite3
import random
from datetime import datetime, timedelta
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH  = os.path.join(BASE_DIR, 'hospital_analytics.db')

DEPARTMENTS = ['General', 'Cardiology', 'Neurology', 'Orthopaedic',
               'Paediatric', 'Gynaecology', 'Dermatology']
DOCTORS = {
    'General':      ['Dr. Rahul Sharma',  'Dr. Priya Nair'],
    'Cardiology':   ['Dr. Arun Kumar',    'Dr. Meena Pillai'],
    'Neurology':    ['Dr. Suresh Menon',  'Dr. Anitha George'],
    'Orthopaedic':  ['Dr. Vijay Patel',   'Dr. Rekha Das'],
    'Paediatric':   ['Dr. Kavitha Iyer',  'Dr. Ravi Krishnan'],
    'Gynaecology':  ['Dr. Shalini Reddy', 'Dr. Lakshmi Bose'],
    'Dermatology':  ['Dr. Deepak Nair',   'Dr. Suma Varma'],
}
CONSULT_FEE = {
    'General':50,'Cardiology':120,'Neurology':110,
    'Orthopaedic':100,'Paediatric':70,'Gynaecology':90,'Dermatology':80
}
GENDERS  = ['Male','Female']
STATUSES = ['Confirmed','Confirmed','Confirmed','Cancelled','No-Show']
AGE_RANGE= {'General':(18,80),'Cardiology':(40,80),'Neurology':(30,75),
             'Orthopaedic':(25,75),'Paediatric':(1,15),'Gynaecology':(18,55),'Dermatology':(15,60)}
TIME_SLOTS=['09:00 AM','09:30 AM','10:00 AM','10:30 AM','11:00 AM',
            '11:30 AM','02:00 PM','02:30 PM','03:00 PM','03:30 PM','04:00 PM']
SYMPTOMS={'General':['Fever','Cold','Headache','Body Pain','Fatigue'],
          'Cardiology':['Chest Pain','Palpitations','Shortness of Breath','High BP'],
          'Neurology':['Migraine','Dizziness','Memory Loss','Numbness'],
          'Orthopaedic':['Back Pain','Knee Pain','Joint Pain','Fracture'],
          'Paediatric':['Fever','Cough','Ear Pain','Rash'],
          'Gynaecology':['Irregular Cycle','Pelvic Pain','Routine Checkup'],
          'Dermatology':['Acne','Rash','Eczema','Hair Loss','Skin Allergy']}

def generate_data():
    conn = sqlite3.connect(DB_PATH)
    cur  = conn.cursor()
    cur.execute("DROP TABLE IF EXISTS Appointments")
    cur.execute("""CREATE TABLE Appointments(
        APPOINTMENT_ID TEXT PRIMARY KEY, PATIENT_NAME TEXT, AGE INTEGER,
        GENDER TEXT, DEPARTMENT TEXT, DOCTOR_NAME TEXT, APPOINTMENT_DATE TEXT,
        TIME_SLOT TEXT, SYMPTOMS TEXT, STATUS TEXT,
        CONSULT_FEE REAL, REVENUE REAL, WAIT_TIME_MINS INTEGER)""")
    rows=[]
    start=datetime(2024,1,1)
    fm=['Rahul','Amit','Suresh','Vijay','Arun','Deepak','Ravi','Arjun','Nikhil','Kiran']
    ff=['Priya','Anitha','Meena','Lakshmi','Shalini','Kavitha','Suma','Rekha','Divya','Pooja']
    ln=['Sharma','Kumar','Nair','Patel','Reddy','Iyer','Das','Menon','Bose','Varma']
    for i in range(1,2001):
        dept=random.choice(DEPARTMENTS)
        doctor=random.choice(DOCTORS[dept])
        gender=random.choice(GENDERS)
        name=f"{random.choice(fm if gender=='Male' else ff)} {random.choice(ln)}"
        lo,hi=AGE_RANGE[dept]
        age=random.randint(lo,hi)
        date=start+timedelta(days=random.randint(0,364))
        status=random.choice(STATUSES)
        fee=CONSULT_FEE[dept]
        revenue=fee if status=='Confirmed' else 0
        rows.append((f'APT{str(i).zfill(5)}',name,age,gender,dept,doctor,
                     date.strftime('%Y-%m-%d'),random.choice(TIME_SLOTS),
                     random.choice(SYMPTOMS[dept]),status,fee,revenue,random.randint(5,45)))
    cur.executemany("INSERT INTO Appointments VALUES(?,?,?,?,?,?,?,?,?,?,?,?,?)",rows)
    conn.commit(); conn.close()
    print(f"Hospital database created with {len(rows)} appointment records!")

if __name__=='__main__':
    generate_data()
