# Python Calculator Application — Streamlit Dashboard

A Python calculator with a web dashboard. The original calculator logic and pytest tests are retained; Streamlit provides a browser-based interface and session calculation history.

## Features
- Addition, subtraction, multiplication, division, modulo and exponentiation
- Integer and decimal inputs
- Division/modulo-by-zero error handling
- Streamlit dashboard with calculation history
- Clear-history control
- Existing pytest unit tests

## Requirements
- Python 3.10+

## Setup on Windows
Open PowerShell in this project folder and run:
```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements-dev.txt
```
If PowerShell blocks activation, run `Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass` and activate again.

## Run the dashboard
```powershell
python -m streamlit run streamlit_app.py
```
Then open the local URL shown in the terminal (usually http://localhost:8501).

## Run tests
```powershell
python -m pytest -v
```

## Project structure
```text
Python_Calculator_Application/
├── calculator.py
├── streamlit_app.py
├── calculator/
│   ├── __init__.py
│   ├── app.py
│   └── operations.py
├── tests/
│   └── test_operations.py
├── requirements-dev.txt
├── README.md
└── LICENSE
```
