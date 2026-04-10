import qrcode
import csv
import os

BASE_URL = "https://scale-sasquatch-prompter.ngrok-free.dev/validate?id="  # replace with your IP

os.makedirs("qr_codes", exist_ok=True)

with open('students.csv') as f:
    reader = csv.DictReader(f)

    for row in reader:
        student_id = row['id']
        url = BASE_URL + student_id

        qr = qrcode.make(url)
        qr.save(f"qr_codes/{student_id}.png")