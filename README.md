# 💼 Job Eligibility Web Application

A web-based application that evaluates whether a candidate is eligible for technical roles using **Flask (Python)** and **Prolog (SWI-Prolog)**.

## 🚀 Features

* Select job sector (Frontend, Backend, Database, Programming)
* Enter experience and skills
* Calculates skill match percentage
* Determines eligibility using rule-based logic

## 🧠 Tech Stack

* Python (Flask)
* SWI-Prolog
* HTML/CSS
* Subprocess (Flask ↔ Prolog integration)

## ⚙️ How It Works

1. User selects a job sector
2. Enters experience and skills
3. Flask sends input to Prolog (`job.pl`)
4. Prolog evaluates:

   * Minimum 1 year experience
   * At least 2 matching skills
5. Returns:

   * Eligibility status
   * Match percentage

## 📂 Project Structure

app.py → Flask backend
job.pl → Prolog logic rules
templates/ → HTML pages
static/ → CSS

## ▶️ Run Locally

```bash
pip install Flask
python app.py
```

Ensure SWI-Prolog is installed and `swipl` is added to PATH.

Open:
http://127.0.0.1:5000

## 📊 Example Output

* Eligible: Yes
* Match: 75%

## 🔥 Key Highlight

This project demonstrates **integration of Python with Prolog**, separating business logic from application logic using a rule-based engine.

## 📌 Future Improvements

* Resume-based skill extraction
* AI-based skill recommendations
* User login system
