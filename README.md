# Student Grade Analyzer

A Python Flask web application to calculate student totals, averages, percentages, grades, and pass/fail status.

## Run in VS Code

1. Install Python 3.10 or newer.
2. Open this folder in VS Code.
3. Open Terminal > New Terminal.
4. Create a virtual environment:
   - Windows: `py -m venv .venv`
5. Activate it:
   - PowerShell: `.venv\Scripts\Activate.ps1`
   - Command Prompt: `.venv\Scripts\activate`
6. Install dependencies: `python -m pip install -r requirements.txt`
7. Run: `python app.py`
8. Open `http://127.0.0.1:5000` in your browser.

## Grading rules

- A+: 90–100%
- A: 80–89%
- B: 70–79%
- C: 60–69%
- D: 50–59%
- F: below 50%
- A mark below 35 in any subject means FAIL, regardless of percentage.
