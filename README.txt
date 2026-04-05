# Cap-and-Trade Emissions Monitoring Dashboard
## Django Static Dashboard — EMAT115

---

## HOW TO RUN (Step-by-Step)

### Step 1 — Install Python
Make sure Python 3.10+ is installed.
Check: open terminal and type:
    python --version
or
    python3 --version

### Step 2 — Open Terminal in the project folder
Navigate into the project folder:
    cd emissions_dashboard

### Step 3 — Create a virtual environment (recommended)
    python -m venv venv

Activate it:
  Windows:
    venv\Scripts\activate

  Mac/Linux:
    source venv/bin/activate

### Step 4 — Install Django
    pip install -r requirements.txt

### Step 5 — Run the server
    python manage.py runserver

### Step 6 — Open your browser
Go to:
    http://127.0.0.1:8000/

You should see the full Cap-and-Trade dashboard!

---

## Project Structure

emissions_dashboard/
├── manage.py                         ← Django entry point
├── requirements.txt                  ← Python dependencies
├── emissions_dashboard/
│   ├── settings.py                   ← Django settings
│   ├── urls.py                       ← Main URL router
│   └── wsgi.py
└── dashboard/
    ├── views.py                      ← All dashboard data lives here
    ├── urls.py                       ← Dashboard URL
    └── templates/
        └── dashboard/
            └── index.html            ← The full HTML dashboard

---

## How to Edit the Data
Open dashboard/views.py and change any values in the `context` dictionary.
For example, to change the carbon price:
    'carbon_price': 34.50,  ← change this number

The page will reload and show the new values.

---

## Dashboard Sections (from EMAT115 requirements)

A) INPUT — Emission Volume, Rate, Source Type, Allowances, Companies
B) OPERATING VARIABLES — Emission Stream (CO₂%, NOx, SO₂, Pressure) + Policy/Market (Cap, Trading Volume, etc.)
C) PERFORMANCE VARIABLES — Emission Reduction %, Compliance Rate, Economic Savings, Market Efficiency
D) OUTPUT — Final Emissions Level, Carbon Credits Sold, Fines & Penalties, Air Quality

---

## To Stop the Server
Press Ctrl+C in the terminal.
