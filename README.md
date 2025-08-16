Career Counselor Chatbot

An AI-powered chatbot that helps users explore career options, parse resumes, and match job roles based on their skills and interests.

🚀 Features

Interactive chatbot for career guidance

Resume parser to extract skills and experience

Job role matcher for personalized career suggestions

Predefined role descriptions (Doctor, Data Scientist, IAS, etc.)

Web-based UI with templates and styling

📂 Project Structure
CareerCounselorChatbot/
│── app.py                 # Main Flask application  
│── requirements.txt        # Project dependencies  
│── instance/careerchatbot.db # SQLite database  
│── model/  
│   ├── job_matcher.py      # Job matching logic  
│   ├── resume_parser.py    # Resume parsing logic  
│── static/css/style.css    # Stylesheets  
│── templates/              # HTML templates  
│   ├── index.html  
│   ├── chatbot.html  
│   ├── upload.html  
│   ├── result.html  
│   ├── roles/              # Career role descriptions  

⚙️ Installation

Clone the repository:

git clone https://github.com/your-username/CareerCounselorChatbot.git
cd CareerCounselorChatbot/CareerCounselorChatbot


Create a virtual environment (recommended):

python -m venv venv
source venv/bin/activate   # On Mac/Linux  
venv\Scripts\activate      # On Windows  


Install dependencies:

pip install -r requirements.txt


Run the application:

python app.py


Open in browser:

http://127.0.0.1:5000/

🧑‍💻 Usage

Visit the home page and start chatting with the Career Counselor.

Upload a resume (PDF/DOC) for career suggestions.

Explore career role descriptions under the "Roles" section.

📸 Screenshots (Optional)

Add screenshots of your UI here for better presentation.

🤝 Contributing

Contributions, issues, and feature requests are welcome!
Feel free to fork the project and submit a pull request.

📜 License

This project is licensed under the MIT License.
