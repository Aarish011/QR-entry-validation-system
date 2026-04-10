# QR-Based Student Entry Validation System

## Project Description

This project is a QR-based Student Entry Validation System built with Python and Flask. It lets students use QR codes to validate entry and log attendance automatically.

The system solves common problems with manual entry:

- avoids manual sign-in and paper registers
- prevents duplicate entries by marking QR scans as used
- provides fast, automated validation for students and event organizers
- keeps attendance records in a digital CSV file for easy tracking

## Features

- QR code generation for each student
- Unique ID-based validation for each QR scan
- Real-time scanning using a mobile camera
- Duplicate entry prevention using a status flag
- Attendance logging in a separate `attendance.csv` file
- Works over LAN or through `ngrok` HTTPS tunneling

## Tech Stack

- Python (Flask)
- CSV files as a lightweight database
- HTML and JavaScript for the front end
- `html5-qrcode` for scanning via mobile camera
- `qrcode` library in Python for QR generation
- `ngrok` for HTTPS tunneling and remote access

## Project Structure

```
app.py
generate_qr.py
students.csv
attendance.csv
requirements.txt
ngrok-v3-stable-windows-amd64/
qr_codes/
static/
    scanner.js
templates/
    scanner.html
    result.html
```

## Setup Instructions

Follow these steps to run the project locally on Windows.

1. Create a virtual environment

```powershell
python -m venv .venv
```

2. Activate the virtual environment

```powershell
.\.venv\Scripts\activate
```

3. Install dependencies

```powershell
python -m pip install -r requirements.txt
```

4. Run the Flask app

```powershell
python app.py
```

5. Start ngrok for HTTPS tunneling

```powershell
cd ngrok-v3-stable-windows-amd64
.\ngrok.exe http 5000
```

6. Generate QR codes for students

```powershell
python generate_qr.py
```

> Note: Update the `BASE_URL` in `generate_qr.py` to match your local or ngrok URL before generating QR codes.

## How It Works

1. Each student is stored in `students.csv` with an ID, name, email, and status.
2. `generate_qr.py` creates a QR code image for each student and encodes a URL like `https://<host>/validate?id=<student_id>`.
3. The student scans the QR code with a mobile camera using the web scanner page.
4. Flask receives the request at `/validate` and checks the student ID in `students.csv`.
5. If the ID is valid and not used, the system marks the student as used and logs attendance in `attendance.csv`.
6. If the ID is invalid or already used, the system rejects the entry.

## CSV Format

### `students.csv`

- `id` — unique student identifier
- `name` — student name
- `email` — student email
- `status` — entry status (`unused` / `used`)

Example:

```
id,name,email,status
101,Alex Smith,alex@example.com,unused
102,Maya Patel,maya@example.com,unused
```

### `attendance.csv`

- `id` — student ID
- `name` — student name
- `time` — timestamp of entry

Example:

```
id,name,time
101,Alex Smith,2026-04-11 10:15:32
```

## Usage Instructions

- Register students by adding rows to `students.csv`.
- Run `generate_qr.py` after setting the correct `BASE_URL`.
- The script generates QR code PNG files in `qr_codes/`.
- Open the Flask app in a browser or mobile device.
- Scan the QR code from the mobile camera view.
- The app validates the ID and displays a success or failure message.
- Valid scans update `students.csv` and append an entry to `attendance.csv`.

## Screenshots

> Add screenshot images here after running the app.
>
> - `templates/scanner.html` view
> - scan result page
> - generated `qr_codes/` images

## Future Improvements

- Replace CSV with a real database such as SQLite or PostgreSQL
- Add an admin dashboard for student management
- Automate email notifications for attendance logs
- Add QR encryption or secure token validation

## Troubleshooting

- Camera not working
  - Use HTTPS or run through `ngrok` to allow mobile camera access
- ngrok link not working
  - Restart `ngrok` and update the `BASE_URL` in `generate_qr.py`
- Module not found
  - Activate the virtual environment and install requirements again
- Wrong QR URL
  - Regenerate QR codes after updating the `BASE_URL`

## Author

- Project created by a student developer for a college-level web designing or software project competition
- Simple, practical, and beginner-friendly entry validation system using Flask and QR scanning
