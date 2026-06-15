# -*- coding: utf-8 -*-
"""
Created on Fri Nov 22 21:11:07 2024
@author: Himanshi Tanwar
Project on The T-Two Hospital
Developed by: Ms. Himanshi Tanwar
"""
import os
import builtins
import pandas as pd

project_title = 'The T-Two Hospital Management system'

def safe_input(prompt):
    try:
        return builtins.input(prompt)
    except EOFError:
        print('\nNo input available. Exiting.')
        raise SystemExit

input = safe_input
main_menu = '''1. Patient
2. Doctor
3. Appointment
4. Billing
5. Equipments
6. Emergency
7. Mortuary
8. Exit
'''
Patient_menu = '''1. Add a Patient
2. Display All Patients
3. Search Patient
4. Update Patient Profile
5. Remove Patient
6. Bed availability
7. Return to Main Menu
'''
Doctor_menu = '''1. Add a Doctor
2. Display All Doctors
3. Search Doctor
4. Update Doctor Details
5. Remove Doctor
6. Available Doctor
7. Return to Main Menu
'''
Appointment_menu = '''1. Book an Appointment
2. Display All Appointments
3. Cancel an Appointment
4. Search an Appointment
5. Modify an Appointment
6. Return to main menu
'''
Billing_menu = '''1. Generate a new Bill
2. Display All Bills
3. Search Bill
4. Total Balance
5. Return to main menu
'''
Equipments_menu = '''1. Add an Equipment
2. Discard an Equipment
3. Repairing info of an Equipment
4. Display all equipments
5. Search an Equipment
6. Equipment Availability
7. Return to main menu
'''
Emergency_menu = '''1. Add an Emergency
2. Modify an Emergency
3. remove an Emergency
4. Bed Availability
5. Patient Current State
6. Blood Availability

7. Display All Emergencies
8. OT or ICU Availability
9. Return to main menu
'''
Mortuary_menu = '''1. Postmortem
2. Book a funeral/store a body
3. Display all body stored
4. Display all postmortem
5. Display all funeral
6. Fund a funeral
7. Return to main menu
'''


def safe_load_csv(path, index_col=None, columns=None):
    """Load a CSV if exists, otherwise return empty DataFrame with columns."""
    if os.path.exists(path):
        try:
            return pd.read_csv(path, index_col=index_col, dtype=str)
        except Exception:
            return pd.DataFrame(columns=columns)
    else:
        return pd.DataFrame(columns=columns)


def ensure_index_strings(df):
    try:
        df.index = df.index.map(str)
    except Exception:
        pass


def main():
    while True:
        print(project_title)
        print(main_menu)
        try:
            mch = int(safe_input('Enter your choice : '))
        except ValueError:
            print('Invalid choice. Enter a number.')
            continue

        print()
        if mch == 1:  # Patient
            # Patient_ID,First_Name,Last_Name,Disease,Blood_Group,DOB,Gender,Address,ContactNo
            while True:
                print(Patient_menu)
                PatientDf = safe_load_csv('Patient.csv', index_col='Patient_ID',
                                          columns=['First_Name', 'Last_Name', 'Disease', 'Blood_Group',
                                                   'DOB', 'Gender', 'Address', 'ContactNo'])
                RoomDf = safe_load_csv('Room.csv', index_col='Room')
                ensure_index_strings(PatientDf)
                ensure_index_strings(RoomDf)
                try:
                    pch = int(safe_input('Enter your choice: '))
                except ValueError:
                    print('Invalid choice.')
                    continue

                print()
                if pch == 1:  # Add a Patient
                    print('Enter patient details:')
                    PID = safe_input('Enter Patient ID(P0_) : ').strip()
                    P1NAME = safe_input('Enter first name : ').strip()
                    P2NAME = safe_input('Enter last name : ').strip()
                    PDISEASE = safe_input('Enter Disease : ').strip()
                    PBG = safe_input('Enter Blood Group of Patient : ').strip()
                    PDOB = safe_input('Enter Date of birth : ').strip()
                    PGender = safe_input('Enter Patient Gender (F/M) : ').strip()
                    PAddress = safe_input('Enter Address : ').strip()
                    PCONTACT = safe_input('Enter Contact Number : ').strip()
                    PatientDf.loc[PID] = [P1NAME, P2NAME, PDISEASE, PBG, PDOB, PGender, PAddress, PCONTACT]
                    PatientDf.to_csv('Patient.csv')
                    print('New patient has been recorded...')
                    print()
                    safe_input('Press Enter to Continue...')
                elif pch == 2:  # Display all Patients
                    print(PatientDf)
                    print()
                    safe_input('Press Enter to Continue...')
                elif pch == 3:  # Search Patient
                    PID = safe_input('Enter Patient ID to be searched(PO_): ').strip()
                    if PID in PatientDf.index:
                        print(PatientDf.loc[PID, :])
                    else:
                        print('Patient ID', PID, 'does not Exist!!!')
                    print()
                    safe_input('Press Enter to Continue...')
                elif pch == 4:  # Update Patient Profile
                    UPID = safe_input('Enter Patient ID to be Updated(PO_) : ').strip()
                    UPCOL = safe_input('Enter the Column Name to be Updated : ').strip()
                    UPVAL = safe_input('Enter the Updated Value : ').strip()
                    if UPID in PatientDf.index:
                        PatientDf.loc[UPID, UPCOL] = UPVAL
                        print(PatientDf)
                        PatientDf.to_csv('Patient.csv')
                    else:
                        print('Patient ID', UPID, 'does not Exist!!!')
                    print()
                    safe_input('Press Enter to Continue...')
                elif pch == 5:  # Remove Patient
                    PID = safe_input('Enter Patient ID to be deleted(P0_) : ').strip()
                    if PID in PatientDf.index:
                        PatientDf.drop(PID, axis=0, inplace=True)
                        print(PatientDf)
                        PatientDf.to_csv('Patient.csv')
                    else:
                        print('Patient ID', PID, ' does not Exist!!!')
                    print()
                    safe_input('Press Enter to Continue...')
                elif pch == 6:  # Room Availability
                    room = safe_input('Enter room Type and Number to Check availibility for : ').strip()
                    if room in RoomDf.index and RoomDf.loc[room, 'Occupancy'] == 'IDLE':
                        print('Room', room, 'is available...')
                    else:
                        print('Room', room, 'is Occupied...')
                    print()
                    safe_input('Press Enter to Continue...')
                elif pch == 7:  # return to Main Menu
                    break

        elif mch == 2:  # Doctor
            # Dr_ID,Dr_Name,Spcl,DOB,Sal,Contact,Gender,Availability
            while True:
                print(Doctor_menu)
                DocDf = safe_load_csv('Doctor.csv', index_col='Dr_ID',
                                      columns=['Dr_Name', 'Spcl', 'DOB', 'Sal', 'Contact', 'Gender', 'Availability'])
                ensure_index_strings(DocDf)
                try:
                    dch = int(safe_input('Enter your Choice : '))
                except ValueError:
                    print('Invalid choice.')
                    continue

                print()
                if dch == 1:  # Add a Doctor
                    Dr_ID = safe_input('Enter Doctor ID (D00_): ').strip()
                    Dr_Name = safe_input('Enter Doctor Name : ').strip()
                    spcl = safe_input('Enter Doctor Specialisation : ').strip()
                    DrDOB = safe_input('Date of birth of Doctor : ').strip()
                    Sal = safe_input('Enter salary : ').strip()
                    DrContact = safe_input('Enter Contact : ').strip()
                    DrGender = safe_input('Enter Doctor Gender : ').strip()
                    Availability = safe_input('Enter Availability (Yes/No) : ').strip()
                    DocDf.loc[Dr_ID] = [Dr_Name, spcl, DrDOB, Sal, DrContact, DrGender, Availability]
                    print('New Doctor has been Recorded')
                    DocDf.to_csv('Doctor.csv')
                    print()
                    safe_input('Press Enter to Continue...')
                elif dch == 2:  # Display All Doctors
                    print(DocDf)
                    print()
                    safe_input('Press Enter to Continue...')
                elif dch == 3:  # Search a Doctor
                    Dr_ID = safe_input('Enter Doctor ID to be searched (D00_): ').strip()
                    if Dr_ID in DocDf.index:
                        print(DocDf.loc[Dr_ID, :])
                    else:
                        print('Doctor ID', Dr_ID, ' Not Found!!!')
                    print()
                    safe_input('Press Enter to Continue...')
                elif dch == 4:  # Update Doctor Details
                    UDrID = safe_input('Enter Doctor ID to be Updated(D00_): ').strip()
                    UDrCOL = safe_input('Enter the Column Name to be Updated : ').strip()
                    UDrVAL = safe_input('Enter the Updated Value : ').strip()
                    if UDrID in DocDf.index:
                        DocDf.loc[UDrID, UDrCOL] = UDrVAL
                        print(DocDf)
                        DocDf.to_csv('Doctor.csv')
                    else:
                        print('Doctor ID', UDrID, 'does not Exist!!!')
                    print()
                    safe_input('Press Enter to Continue...')
                elif dch == 5:  # Remove Doctor
                    Dr_ID = safe_input('Enter Doctor ID to be searched (D00_): ').strip()
                    if Dr_ID in DocDf.index:
                        DocDf.drop(Dr_ID, axis=0, inplace=True)
                        print(DocDf)
                        DocDf.to_csv('Doctor.csv')
                    else:
                        print('Doctor ID', Dr_ID, 'Not found!!!!')
                    print()
                    safe_input('Press Enter to Continue...')
                elif dch == 6:  # Available Doctor
                    DOC = safe_input('Enter Doctor ID to check availability for(D00_): ').strip()
                    if DOC in DocDf.index and DocDf.loc[DOC, 'Availability'] == 'Yes':
                        print('Doctor ID', DOC, 'is available...')
                    else:
                        print('Doctor ID', DOC, 'is busy.....')
                    print()
                    safe_input('Press Enter to Continue...')
                elif dch == 7:  # return to main menu
                    break

        elif mch == 3:  # Appointment
            # Apt_No,P_Name,P_No,Apt_Date,Apt_time,Dr_Name,Visit_type,Status
            while True:
                print(Appointment_menu)
                AptDf = safe_load_csv('Appointment.csv', index_col='Apt_No',
                                      columns=['P_Name', 'P_No', 'Apt_Date', 'Apt_time', 'Dr_Name', 'Visit_type', 'Status'])
                ensure_index_strings(AptDf)
                try:
                    apch = int(safe_input('Enter your choice: '))
                except ValueError:
                    print('Invalid choice.')
                    continue

                print()
                if apch == 1:  # Book an Appointment
                    print('Enter appointment details:')
                    APNO = safe_input('Enter Appointment Number (Apt_) : ').strip()
                    PNAME = safe_input('Enter Patient Full Name : ').strip()
                    PCONTACT = safe_input('Enter Patient Contact Number : ').strip()
                    APDATE = safe_input('Enter Appointment Date(DD-MM-YYYY) : ').strip()
                    APTIME = safe_input('Enter Appointment Time(HH:MM:SS) : ').strip()
                    DOCNAME = safe_input('Enter Doctor Name to visit : ').strip()
                    APVISIT = safe_input('Enter Visit Type : ').strip()
                    APSTATUS = safe_input('Enter Appointment Status : ').strip()
                    AptDf.loc[APNO] = [PNAME, PCONTACT, APDATE, APTIME, DOCNAME, APVISIT, APSTATUS]
                    AptDf.to_csv('Appointment.csv')
                    print()
                    safe_input('Press Enter to Continue...')
                elif apch == 2:  # Display All Appointments
                    print(AptDf)
                    print()
                    safe_input('Press Enter to Continue...')
                elif apch == 3:  # Cancel an Appointment
                    CAPNO = safe_input('Enter the Appointment number that is to be Cancelled :').strip()
                    if CAPNO in AptDf.index:
                        AptDf.loc[CAPNO, 'Status'] = 'Cancelled'
                        AptDf.to_csv('Appointment.csv')
                        print(AptDf.loc[CAPNO])
                    else:
                        print('Appointment number', CAPNO, 'Does not exist!!!')
                    print()
                    safe_input('Press Enter to Continue...')
                elif apch == 4:  # Search an Appointment
                    APNO = safe_input('Enter Appointment Number to be searched(Apt_): ').strip()
                    if APNO in AptDf.index:
                        print(AptDf.loc[APNO, :])
                    else:
                        print('Appointment Number', APNO, 'does not Exist!!!')
                    print()
                    safe_input('Press Enter to Continue...')
                elif apch == 5:  # Modify an Appointment
                    MAPNO = safe_input('Enter Appointment Number to be modified(Apt_) : ').strip()
                    MAPCOL = safe_input('Enter Column Name to be modified : ').strip()
                    MAPVAL = safe_input('Enter the Modified Value : ').strip()
                    if MAPNO in AptDf.index:
                        AptDf.loc[MAPNO, MAPCOL] = MAPVAL
                        AptDf.to_csv('Appointment.csv')
                        print(AptDf.loc[MAPNO])
                    else:
                        print('Appointment number', MAPNO, 'does not exist!!!')
                    print()
                    safe_input('Press Enter to Continue...')
                elif apch == 6:  # Return to Main Menu
                    break

        elif mch == 4:  # Billing
            # B_NO,B_date,P_Name,Total
            while True:
                print(Billing_menu)
                BillDf = safe_load_csv('BILLING.csv', index_col='B_NO', columns=['B_date', 'P_Name', 'Total'])
                ensure_index_strings(BillDf)
                try:
                    bch = int(safe_input('Enter your Choice : '))
                except ValueError:
                    print('Invalid choice.')
                    continue

                print()
                if bch == 1:  # generate a new bill
                    B_NO = safe_input('Enter Bill Number(B_) : ').strip()
                    B_Date = safe_input('Enter Bill date (DD-MM-YYYY) : ').strip()
                    P_Name = safe_input('Enter Patient Name : ').strip()
                    Total = safe_input('Enter Total Fee : ').strip()
                    BillDf.loc[B_NO] = [B_Date, P_Name, Total]
                    print('New Bill Created')
                    BillDf.to_csv('BILLING.csv')
                    print()
                    safe_input('Press Enter to Continue...')
                elif bch == 2:  # Display all bills
                    print(BillDf)
                    print()
                    safe_input('Press Enter to Continue...')
                elif bch == 3:  # search a bill
                    SBNO = safe_input('Enter Bill number to be searched(B_) : ').strip()
                    if SBNO in BillDf.index:
                        print(BillDf.loc[SBNO, :])
                    else:
                        print('Bill Number', SBNO, 'does not exist')
                    print()
                    safe_input('Press Enter to Continue...')
                elif bch == 4:  # hospital balance
                    try:
                        ttl = BillDf['Total'].astype(float).sum()
                    except Exception:
                        ttl = 'N/A'
                    print(ttl)
                    print()
                    safe_input('Press Enter to Continue...')
                elif bch == 5:  # return to main menu
                    break

        elif mch == 5:  # Equipments
            # E_ID,E_NAME,E_TYPE,MFD,E_STATUS,DISCARD_DATE,OCCUPANCY,COST,QUANTITY
            while True:
                print(Equipments_menu)
                EQPDf = safe_load_csv('EQUIPMENT.csv', index_col='E_ID',
                                      columns=['E_NAME', 'E_TYPE', 'MFD', 'E_STATUS', 'DISCARD_DATE', 'OCCUPANCY', 'COST', 'QUANTITY'])
                ensure_index_strings(EQPDf)
                try:
                    eqpch = int(safe_input('Enter your choice: '))
                except ValueError:
                    print('Invalid choice.')
                    continue

                print()
                if eqpch == 1:  # Add an equipment
                    print('Enter Equipment details:')
                    EQPID = safe_input('Enter Equipment ID(E_) : ').strip()
                    EQPNAME = safe_input('Enter Equipment Name : ').strip()
                    EQPTYPE = safe_input('Enter Equipment Type : ').strip()
                    EQPMFD = safe_input('Enter MFD of Equipment(DD-MM-YYYY) : ').strip()
                    EQPSTATUS = safe_input('Enter Equipment Condition : ').strip()
                    EQPDDATE = safe_input('Enter Discard Date(OR NULL) : ').strip()
                    EQPOCC = safe_input('Enter Equipment Occupancy Condition : ').strip()
                    EQPCOST = safe_input('Enter Cost of Equipment : ').strip()
                    EQPQTY = safe_input('Enter Equipment Quantity :').strip()
                    EQPDf.loc[EQPID] = [EQPNAME, EQPTYPE, EQPMFD, EQPSTATUS, EQPDDATE, EQPOCC, EQPCOST, EQPQTY]
                    EQPDf.to_csv('EQUIPMENT.csv')
                    print('New Equipment Added...')
                    print()
                    safe_input('Press Enter to Continue...')
                elif eqpch == 2:  # Discard an Equipment
                    EQPID = safe_input('Enter the Equipment ID that needs to be Discarded(E_) : ').strip()
                    EQPDDATE = safe_input('Enter the discard date(DD-MM-YYYY) : ').strip()
                    if EQPID in EQPDf.index:
                        EQPDf.loc[EQPID, 'E_STATUS'] = 'Discard'
                        EQPDf.loc[EQPID, 'DISCARD_DATE'] = EQPDDATE
                        EQPDf.to_csv('EQUIPMENT.csv', index=True)
                        print(EQPDf.loc[EQPID])
                    else:
                        print('Equipment ID', EQPID, 'Not Found!!!')
                    print()
                    safe_input('Press Enter to Continue...')
                elif eqpch == 3:  # Repairing Info
                    EQPID = safe_input('Enter Equipment ID to be updated : ').strip()
                    if EQPID in EQPDf.index:
                        EQPDf.loc[EQPID, 'E_STATUS'] = 'Under Repair'
                        EQPDf.to_csv('EQUIPMENT.csv', index=True)
                        print(EQPDf.loc[EQPID])
                    else:
                        print('Equipment ID', EQPID, 'not found!!!')
                    print()
                    safe_input('Press Enter to Continue...')
                elif eqpch == 4:  # Display all equipments
                    print(EQPDf)
                    print()
                    safe_input('Press Enter to Continue...')
                elif eqpch == 5:  # search an equipment
                    EQPID = safe_input('Enter Equipment ID to be searched(E0_) : ').strip()
                    if EQPID in EQPDf.index:
                        print(EQPDf.loc[EQPID, :])
                    else:
                        print('Equipment ID', EQPID, 'does not Exist!!!')
                    print()
                    safe_input('Press Enter to Continue...')
                elif eqpch == 6:  # Equipment Availability
                    EQPID = safe_input('Enter Equipment ID to check availability for(E_) : ').strip()
                    if EQPID in EQPDf.index and str(EQPDf.loc[EQPID, 'OCCUPANCY']).upper() in ('NO', 'FALSE', '0'):
                        print('EQUIPMENT', EQPID, 'is Free to use...')
                    else:
                        print('EQUIPMENT', EQPID, 'Not Available')
                    print()
                    safe_input('Press Enter to Continue...')
                elif eqpch == 7:  # return to Main Menu
                    break

        elif mch == 6:  # Emergency
            # E_No,P_Name,Arrival_Time,E_Status,BG,Bed_assigned,Surgery,OT/ICU
            while True:
                print(Emergency_menu)
                EMDf = safe_load_csv('Emergency_ward.csv', index_col='E_No',
                                     columns=['P_Name', 'Arrival_Time', 'E_Status', 'BG', 'Bed_assigned', 'Surgery', 'OT/ICU'])
                ensure_index_strings(EMDf)
                try:
                    emch = int(safe_input('Enter your choice: '))
                except ValueError:
                    print('Invalid choice.')
                    continue

                print()
                if emch == 1:  # Add an Emergency
                    E_NO = safe_input('Enter emergency number : ').strip()
                    EmPname = safe_input('Enter Patient Full name : ').strip()
                    EARTIME = safe_input('Enter Emergent arrival time(HH:MM:SS) : ').strip()
                    ESTATUS = safe_input('Enter the status of Emergent : ').strip()
                    EBG = safe_input('Enter blood group of the Emergent : ').strip()
                    EMBED = safe_input('Enter the bed assigned status of the Emergent : ').strip()
                    ESURG = safe_input('Enter the surgery status of the Emergent : ').strip()
                    EOT = safe_input('Enter the OT/ICU status of the Emergent : ').strip()
                    EMDf.loc[E_NO] = [EmPname, EARTIME, ESTATUS, EBG, EMBED, ESURG, EOT]
                    EMDf.to_csv('Emergency_ward.csv')
                    print('New Emergency has been recorded...')
                    print()
                    safe_input('Press Enter to Continue...')
                elif emch == 2:  # Modify an Emergency
                    EMNO = safe_input('Enter Emergency Number to be modified : ').strip()
                    EMCOL = safe_input('Enter Column Name to be modified : ').strip()
                    EMVAL = safe_input('Enter the Modified Value : ').strip()
                    if EMNO in EMDf.index:
                        EMDf.loc[EMNO, EMCOL] = EMVAL
                        EMDf.to_csv('Emergency_ward.csv')
                        print(EMDf.loc[EMNO])
                    else:
                        print('Emergency number', EMNO, 'does not exist!!!')
                    print()
                    safe_input('Press Enter to Continue...')
                elif emch == 3:  # Remove an emergency
                    EMNO = safe_input('Enter Emergency Number to be searched : ').strip()
                    if EMNO in EMDf.index:
                        EMDf.drop(EMNO, axis=0, inplace=True)
                        print(EMDf)
                        EMDf.to_csv('Emergency_ward.csv', index=True)
                    else:
                        print('Emergency Number', EMNO, 'Not found!!!!')
                    print()
                    safe_input('Press Enter to Continue...')
                elif emch == 4:  # Room availability
                    room = safe_input('Enter room Type and Number to Check availibility for : ').strip()
                    RoomDf = safe_load_csv('Room.csv', index_col='Room')
                    if room in RoomDf.index and RoomDf.loc[room, 'Occupancy'] == 'IDLE':
                        print('Room', room, 'is available...')
                    else:
                        print('Room', room, 'is Occupied...')
                    print()
                    safe_input('Press Enter to Continue...')
                elif emch == 5:  # Patient Current State
                    EMNO = safe_input('Enter Emergency number to check status for : ').strip()
                    if EMNO in EMDf.index:
                        status = str(EMDf.loc[EMNO, 'E_Status'])
                        if status == 'Level 1':
                            print('Patient is in DEADLY condition(level 1)...')
                        elif status == 'Level 2':
                            print('Patient is in DRASTIC BUT BEARABLE condition(level 2)...')
                        elif status == 'Level 3':
                            print('Patient is SUSTAINED BUT EMERGENT condition(level 3)...')
                        else:
                            print('Patient status:', status)
                    else:
                        print('Emergency Number', EMNO, 'Not Found')
                    print()
                    safe_input('Press Enter to Continue...')
                elif emch == 6:  # Blood Availability
                    BGDf = safe_load_csv('Blood_Bank.csv', index_col='BG')
                    EMBG = safe_input('Enter blood group of the Emergent : ').strip()
                    if EMBG in BGDf.index:
                        try:
                            amt = float(BGDf.loc[EMBG, 'Total_amount(l)'])
                        except Exception:
                            amt = 0
                        if amt > 0:
                            print('Required blood is Available...\nTo Request the blood Contact: 939827212')
                        else:
                            print('Required blood not Available...')
                    else:
                        print('Required blood not Available...')
                    print()
                    safe_input('Press Enter to Continue...')
                elif emch == 7:  # Display All Emergencies
                    print(EMDf)
                    print()
                    safe_input('Press Enter to Continue...')
                elif emch == 8:  # OT or ICU availability
                    room = safe_input('Enter room Type and Number to Check availibility for : ').strip()
                    RoomDf = safe_load_csv('Room.csv', index_col='Room')
                    if room in RoomDf.index and RoomDf.loc[room, 'Occupancy'] == 'IDLE':
                        print('Room', room, 'is available...')
                    else:
                        print('Room', room, 'is Occupied...')
                    print()
                    safe_input('Press Enter to Continue...')
                elif emch == 9:  # return to Main Menu
                    break

        elif mch == 7:  # Mortuary
            # D_ID,D_Name,,D_Date,D_Type,COD,Postmortem,Fund
            while True:
                print(Mortuary_menu)
                MORDf = safe_load_csv('Mortuary.csv', index_col='D_ID',
                                      columns=['D_Name', 'D_Date', 'D_Type', 'COD', 'Postmortem', 'Fund'])
                ensure_index_strings(MORDf)
                try:
                    morch = int(safe_input('Enter your choice: '))
                except ValueError:
                    print('Invalid choice.')
                    continue

                print()
                if morch == 1:  # Add a Postmortem
                    MORID = safe_input('Enter Deceased ID : ').strip()
                    MORNAME = safe_input('Enter Deceased Name : ').strip()
                    MORDATE = safe_input('Enter date of postmortem(DD-MM-YYYY) : ').strip()
                    MORTYPE = 'Store'
                    MORCOD = safe_input('Enter Cause of Death : ').strip()
                    FUND = safe_input('Enter Funds (or NULL) : ').strip()
                    MORDf.loc[MORID] = [MORNAME, MORDATE, MORTYPE, MORCOD, 'Yes', FUND]
                    MORDf.to_csv('Mortuary.csv')
                    print('New postmortem has been recorded...')
                    print()
                    safe_input('Press Enter to Continue...')
                elif morch == 2:  # Book a Funeral/Store A Body
                    MORID = safe_input('Enter Deceased ID : ').strip()
                    MORNAME = safe_input('Enter Deceased Name : ').strip()
                    MORDATE = safe_input('Enter Date of postmortem(DD-MM-YYYY) : ').strip()
                    MORTYPE = safe_input('Enter Type(Funeral/Store) : ').strip()
                    MORCOD = safe_input('Enter Cause of Death : ').strip()
                    MORPM = safe_input('Enter Postmortem requirement(Yes/No) : ').strip()
                    FUND = safe_input('Enter Funds (or NULL) : ').strip()
                    MORDf.loc[MORID] = [MORNAME, MORDATE, MORTYPE, MORCOD, MORPM, FUND]
                    MORDf.to_csv('Mortuary.csv')
                    print('New postmortem has been recorded...')
                    print()
                    safe_input('Press Enter to Continue...')
                elif morch == 3:  # Display all body stored
                    print(MORDf[MORDf['D_Type'] == 'Store'])
                    print()
                    safe_input('Press Enter to Continue...')
                elif morch == 4:  # Display all postmortem
                    print(MORDf[MORDf['Postmortem'] == 'Yes'])
                    print()
                    safe_input('Press Enter to Continue...')
                elif morch == 5:  # Display all funerals
                    print(MORDf[MORDf['D_Type'] == 'Funeral'])
                    print()
                    safe_input('Press Enter to Continue...')
                elif morch == 6:  # Find a funeral
                    FD = safe_input('Enter Deceased ID to be searched(D_): ').strip()
                    if FD in MORDf.index and MORDf.loc[FD, 'D_Type'] == 'Funeral':
                        print(MORDf.loc[FD, :])
                    else:
                        print('Deceased ID', FD, 'does not Exist or is not a Funeral!!!')
                    print()
                    safe_input('Press Enter to Continue...')
                elif morch == 7:  # Return to main menu
                    break

        elif mch == 8:  # Exit
            print('Thank you for using our Project')
            print('This project is developed by Himanshi Tanwar')
            break


if __name__ == '__main__':
    main()
