from flask import Flask, render_template, request
from grade_analyzer import analyze_student

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def index():
    report = None
    error = None

    if request.method == "POST":
        try:
            student_name = request.form.get("student_name", "").strip()
            roll_number = request.form.get("roll_number", "").strip()

            subjects = ["Python", "Mathematics", "English", "Computer Science", "Database"]
            marks = {}

            if not student_name or not roll_number:
                raise ValueError("Please enter both student name and roll number.")

            for subject in subjects:
                raw_mark = request.form.get(subject, "").strip()
                if raw_mark == "":
                    raise ValueError(f"Please enter marks for {subject}.")
                mark = float(raw_mark)
                if not 0 <= mark <= 100:
                    raise ValueError(f"{subject} marks must be between 0 and 100.")
                marks[subject] = mark

            report = analyze_student(student_name, roll_number, marks)

        except ValueError as exc:
            error = str(exc)

    return render_template("index.html", report=report, error=error)

if __name__ == "__main__":
    app.run(debug=True)
