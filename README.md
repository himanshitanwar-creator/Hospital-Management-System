# Hospital Management System

A professional command-line Hospital Management System built with Python and pandas. This project uses CSV files as persistent storage to manage patients, doctors, appointments, billing, equipment, emergency care, mortuary records, and room availability.

## Overview

This application provides a full-featured hospital administration interface through a text-based menu. It is designed for small clinic or hospital use and prioritizes clarity, ease of use, and data persistence via CSV files.

## Key Features

- Patient management: add, view, search, update, and delete patient records
- Doctor management: add, view, search, update, and delete doctor profiles
- Appointment scheduling: book, list, cancel, search, and modify appointments
- Billing tracking: generate bills, list invoices, search bills, and calculate total revenue
- Equipment tracking: add equipment, discard items, register repairs, and query availability
- Emergency ward management: record emergency cases, monitor status, bed availability, and blood availability
- Mortuary operations: add postmortem records, manage funerals, and search mortuary entries
- CSV-backed data persistence with schema-aware loading

## Technology Stack

- Python 3
- pandas
- CSV files for data storage

## Repository Contents

- `main.py` — core application and interactive CLI
- `setup_database.py` — creates or normalizes required CSV files and headers
- `populate_sample_data.py` — adds example records to empty CSV files
- `Patient.csv`, `Doctor.csv`, `Appointment.csv`, `BILLING.csv`, `EQUIPMENT.csv`, `Emergency_ward.csv`, `Mortuary.csv`, `Room.csv`, `Blood_Bank.csv`, `STAFF.csv` — data tables used by the application

## Prerequisites

- Python 3.8 or newer
- `pandas` library

## Installation

1. Clone the repository:

```bash
git clone https://github.com/himanshitanwar-creator/Hospital-Management-System.git
cd Hospital-Management-System
```

2. Install dependencies:

```bash
python3 -m pip install pandas
```

## Setup

Before running the application, ensure the CSV files are initialized properly. Use the helper script:

```bash
python3 setup_database.py
```

If your project files are empty or you want starter data, run:

```bash
python3 populate_sample_data.py
```

## Running the Application

Start the CLI application with:

```bash
python3 main.py
```

Follow the menu prompts to manage patients, doctors, appointments, billing, equipment, emergency cases, and mortuary records.

## Data Files and Formats

### `Patient.csv`
- Patient_ID
- First_Name
- Last_Name
- Disease
- Blood_Group
- DOB
- Gender
- Address
- ContactNo

### `Doctor.csv`
- Dr_ID
- Dr_Name
- Spcl
- DOB
- Sal
- Contact
- Gender
- Availability

### `Appointment.csv`
- Apt_No
- P_Name
- P_No
- Apt_Date
- Apt_time
- Dr_Name
- Visit_type
- Status

### `BILLING.csv`
- B_NO
- B_date
- P_Name
- Total

### `EQUIPMENT.csv`
- E_ID
- E_NAME
- E_TYPE
- MFD
- E_STATUS
- DISCARD_DATE
- OCCUPANCY
- COST
- QUANTITY

### `Emergency_ward.csv`
- E_No
- P_Name
- Arrival_Time
- E_Status
- BG
- Bed_assigned
- Surgery
- OT/ICU

### `Mortuary.csv`
- D_ID
- D_Name
- D_Date
- D_Type
- COD
- Postmortem
- Fund

### `Room.csv`
- Room
- Occupancy

### `Blood_Bank.csv`
- BG_ID
- BG
- Total_amount(l)
- Total_Donor(M)
- Total_Donor(F)

### `STAFF.csv`
- StaffID
- Username
- ContactNo
- EmailID
- Role

## Notes

- `main.py` uses safe input handling to avoid crashes when stdin is unavailable.
- The application uses pandas to read and write CSV files with consistent column headers.
- Existing files remain intact when running `setup_database.py`; only missing files or mismatched headers are corrected.

## Contribution

Contributions are welcome through issues or pull requests. If you extend this project, consider adding:

- graphical user interface
- authentication and authorization
- data validation and input sanitization
- file backup and restore support

## License

No license specified. Add a license file if you want to share or distribute this project publicly.

