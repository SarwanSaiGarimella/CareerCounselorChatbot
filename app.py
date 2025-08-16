from flask import Flask, render_template, request, redirect, url_for
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime
import os
import pdfplumber
from model.resume_parser import extract_skills
from model.job_matcher import match_jobs

app = Flask(__name__)

# Database setup
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///careerchatbot.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db = SQLAlchemy(app)

# Upload folder
UPLOAD_FOLDER = 'uploads'
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

# Resume Model
class Resume(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    filename = db.Column(db.String(120), nullable=False)
    upload_date = db.Column(db.DateTime, default=datetime.utcnow)

# Home page
@app.route('/')
def home():
    year = datetime.now().year
    return render_template('index.html', year=year)

# Upload page
@app.route('/upload', methods=['GET', 'POST'])
def upload():
    if request.method == 'POST':
        file = request.files['resume']
        if file:
            filename = file.filename
            filepath = os.path.join(UPLOAD_FOLDER, filename)
            file.save(filepath)

            # Save to DB
            resume = Resume(filename=filename)
            db.session.add(resume)
            db.session.commit()

            # Extract skills
            with pdfplumber.open(filepath) as pdf:
                text = ''
                for page in pdf.pages:
                    text += page.extract_text() or ''
                skills = extract_skills(text)
                matches = match_jobs(skills)

            return render_template('result.html', skills=skills, matches=matches)

    return render_template('upload.html')

# Result page
@app.route('/result')
def result():
    return render_template('result.html', skills=[], matches=[])

# Chatbot page
@app.route('/chatbot')
def chatbot():
    return render_template('chatbot.html')

# Category page (e.g., CIVILS, SOFTWARE)
@app.route('/category/<domain>')
def category_page(domain):
    domain_titles = {
        "software": "Software",
        "civil": "Civils",
        "banking": "Banking",
        "medical": "Medical",
        "agriculture": "Agriculture",
        "govt": "Government Exams"
    }

    job_roles = {
        "civil": ["ias", "ips", "group-i","ifs"],
        "software": ["fullstack", "datascientist", "backend", "frontend", "devops"],
        "banking": ["po", "clerk", "so"],
        "medical": ["nurse", "doctor", "surgeon", "pharmacist"],
        "agriculture": ["agriculture-officer", "scientist", "researcher"],
        "govt": ["ssc", "rrb", "psu"]
    }

    title = domain_titles.get(domain, "Unknown Domain")
    roles = job_roles.get(domain, [])
    return render_template('category.html', domain=domain, title=title, roles=roles)

# Role-specific page using separate HTML file per role
@app.route('/category/<domain>/<role>')
def role_page(domain, role):
    template_path = f'roles/{role}.html'
    try:
        return render_template(template_path, domain=domain)
    except:
        return render_template('error.html', message=f"No detailed page found for {role.upper()}.")

# Create DB tables automatically before requests
@app.before_request
def create_tables():
    db.create_all()

# Run app
if __name__ == '__main__':
    app.run(debug=True)
