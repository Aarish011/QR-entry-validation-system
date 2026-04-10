from flask import Flask, request, render_template
import csv
import datetime

app = Flask(__name__)
CSV_FILE = 'students.csv'

def read_students():
    with open(CSV_FILE, newline='') as f:
        return list(csv.DictReader(f))

def write_students(data):
    with open(CSV_FILE, 'w', newline='') as f:
        writer = csv.DictWriter(f, fieldnames=['id','name','email','status'])
        writer.writeheader()
        writer.writerows(data)

def mark_attendance(student):
    with open('attendance.csv', 'a', newline='') as f:
        writer = csv.writer(f)
        writer.writerow([
            student['id'],
            student['name'],
            datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        ])

@app.route('/')
def home():
    return render_template('scanner.html')

@app.route('/validate')
def validate():
    student_id = request.args.get('id')
    students = read_students()

    for student in students:
        if student['id'] == student_id:

            if student['status'] == 'used':
                return render_template('result.html', msg="❌ Already Used")

            else:
                student['status'] = 'used'
                write_students(students)

                mark_attendance(student)  # ✅ log attendance

                return render_template(
                    'result.html',
                    msg=f"✅ Entry Allowed - {student['name']}"
                )

    # If ID not found
    return render_template('result.html', msg="❌ Invalid ID")

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)