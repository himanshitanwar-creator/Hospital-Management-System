#!/usr/bin/env python3
"""Create and validate required CSV files with correct headers."""
import csv
import os

FILES = {
    'Patient.csv': ['Patient_ID', 'First_Name', 'Last_Name', 'Disease', 'Blood_Group', 'DOB', 'Gender', 'Address', 'ContactNo'],
    'Doctor.csv': ['Dr_ID', 'Dr_Name', 'Spcl', 'DOB', 'Sal', 'Contact', 'Gender', 'Availability'],
    'Appointment.csv': ['Apt_No', 'P_Name', 'P_No', 'Apt_Date', 'Apt_time', 'Dr_Name', 'Visit_type', 'Status'],
    'BILLING.csv': ['B_NO', 'B_date', 'P_Name', 'Total'],
    'EQUIPMENT.csv': ['E_ID', 'E_NAME', 'E_TYPE', 'MFD', 'E_STATUS', 'DISCARD_DATE', 'OCCUPANCY', 'COST', 'QUANTITY'],
    'Emergency_ward.csv': ['E_No', 'P_Name', 'Arrival_Time', 'E_Status', 'BG', 'Bed_assigned', 'Surgery', 'OT/ICU'],
    'Mortuary.csv': ['D_ID', 'D_Name', 'D_Date', 'D_Type', 'COD', 'Postmortem', 'Fund'],
    'Room.csv': ['Room', 'Occupancy'],
    'Blood_Bank.csv': ['BG_ID', 'BG', 'Total_amount(l)', 'Total_Donor(M)', 'Total_Donor(F)'],
    'STAFF.csv': ['StaffID', 'Username', 'ContactNo', 'EmailID', 'Role'],
}


def read_header(path):
    try:
        with open(path, 'r', encoding='utf-8') as f:
            first_line = f.readline().strip()
            return first_line.split(',') if first_line else []
    except FileNotFoundError:
        return []


def write_header(path, headers, preserve_data=True):
    os.makedirs(os.path.dirname(path) or '.', exist_ok=True)
    if preserve_data and os.path.exists(path):
        with open(path, 'r', encoding='utf-8') as f:
            lines = f.readlines()
        if lines:
            lines[0] = ','.join(headers) + '\n'
        else:
            lines = [','.join(headers) + '\n']
        with open(path, 'w', encoding='utf-8', newline='') as f:
            f.writelines(lines)
    else:
        with open(path, 'w', encoding='utf-8', newline='') as f:
            writer = csv.writer(f)
            writer.writerow(headers)


def create_or_fix_files(base_path='.'):  # pragma: no cover
    created = []
    fixed = []
    warnings = []

    for name, headers in FILES.items():
        path = os.path.join(base_path, name)
        if not os.path.exists(path):
            write_header(path, headers, preserve_data=False)
            created.append(name)
            continue

        current_header = read_header(path)
        if current_header != headers:
            if len(current_header) == len(headers) and current_header:
                write_header(path, headers, preserve_data=True)
                fixed.append(name)
            else:
                warnings.append(name)

    return created, fixed, warnings


if __name__ == '__main__':
    created, fixed, warnings = create_or_fix_files()
    for name in created:
        print(f'Created: {name}')
    for name in fixed:
        print(f'Fixed header: {name}')
    for name in warnings:
        print(f'Header mismatch not fixed (column count differs): {name}')
