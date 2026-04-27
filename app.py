from flask import Flask, render_template, request, redirect, url_for, session, flash
import subprocess

app = Flask(__name__)
app.secret_key = 'your_secret_key_here'  # Required for session and flash messages

# Set your SWI-Prolog executable full path here
SWIPL_PATH = r"C:/Users/roshn/swipl/bin/swipl.exe"

# Sector-to-skill mapping consistent with Prolog
SECTOR_SKILLS = {
    "frontend": ["html", "css", "javascript", "react"],
    "backend": ["python", "java", "sql", "api"],
    "database": ["sql", "oracle", "mysql", "nosql"],
    "api": ["rest", "soap", "json", "http"],
    "fullstack": ["html", "css", "javascript", "python", "sql"],
    "programming": ["cplusplus", "java", "python", "algorithms"],
}

def run_prolog(name, experience, skills, sector):
    prolog_skills = [skill.lower().replace(" ", "") for skill in skills]
    prolog_skills_str = "[" + ",".join(prolog_skills) + "]"
    prolog_query = (
        f"consult('job.pl'), "
        f"skill_match_percentage({sector}, {prolog_skills_str}, Percentage), "
        f"(eligible_candidate('{name}', {experience}, {prolog_skills_str}, {sector}) -> "
        f"writeln('eligible'); writeln('not_eligible')), "
        f"format('~2f', [Percentage]), halt."
    )
    process = subprocess.run([SWIPL_PATH, '-q', '-t', 'halt', '-g', prolog_query],
                             capture_output=True, text=True)
    output = process.stdout.strip().split('\n')
    status = output[-2].strip() if len(output) > 1 else ''
    percentage = output[-1].strip() if len(output) > 0 else '0'
    return status, float(percentage)

@app.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        sector = request.form.get('sector')
        if sector:
            return redirect(url_for('job_form', sector=sector))
        flash("Please select a sector.")
    return render_template('index.html')

@app.route('/apply/<sector>', methods=['GET', 'POST'])
def job_form(sector):
    sector_lower = sector.lower()
    skills = SECTOR_SKILLS.get(sector_lower, [])
    if request.method == 'POST':
        name = request.form.get('name', '').strip()
        experience = request.form.get('experience', '').strip()
        selected_skills = request.form.getlist('skills')

        if not (name and experience and selected_skills):
            flash("Please fill all the fields.")
            return redirect(request.url)

        try:
            exp_int = int(experience)
            if exp_int < 1:
                flash("Experience must be at least 1 year.")
                return redirect(request.url)

            status, perc = run_prolog(name, exp_int, selected_skills, sector_lower)
            session['result_data'] = {
                'name': name,
                'sector': sector.capitalize(),
                'eligible': (status == 'eligible'),
                'match_percentage': perc
            }
            return redirect(url_for('result_page'))

        except ValueError:
            flash("Invalid input for experience.")
            return redirect(request.url)

    return render_template('apply.html', sector_name=sector.capitalize(), skills=skills)

@app.route('/result')
def result_page():
    data = session.get('result_data')
    if not data:
        return redirect(url_for('index'))
    return render_template('result.html', data=data)

if __name__ == '__main__':
    app.run(debug=True)
