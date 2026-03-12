🛡️ AI-PhishGuard

AI-Powered Phishing Detection System

AI-PhishGuard is an intelligent phishing detection system that combines machine learning models with rule-based security signals to detect malicious URLs, messages, and social-engineering attempts. Unlike traditional signature-based tools, this system performs multi-layered analysis to assess phishing risk in real time.

This project was developed as part of Hackcentric (GDG GLA University).

📂 Project Structure
Hackcentric_v2/
│
├── ai-phishguard-backend/
│   ├── model/
│   │   ├── url_model.pkl
│   │   ├── url_vectorizer.pkl
│   │   └── vectorizer.pkl
│   │
│   ├── security_engine/
│   │   ├── analyzer.py
│   │   ├── risk_engine.py
│   │   ├── signal_types.py
│   │   ├── social_signals.py
│   │   ├── text_signals.py
│   │   ├── url_parser.py
│   │   └── url_signals.py
│   │
│   ├── ai_phishguard.db
│   ├── app.py
│   ├── db.py
│   ├── render.yaml
│   └── requirements.txt
│
├── login_page/
│   └── login/
│       ├── backend/
│       ├── frontend/
│       └── users.db
│
├── main-frontend/
│   ├── index.html
│   ├── script.js
│   └── style.css
│
└── README.md

🧠 System Architecture (High Level)

Frontend Interface
User submits a URL or message for analysis.

Backend API (Flask)
Handles requests and orchestrates security analysis.

Security Engine

URL parsing & feature extraction

Text & social signal analysis

Rule-based risk scoring

Machine Learning Models

Trained phishing detection model

Vectorizers for feature transformation

Risk Decision Engine
Combines ML confidence and heuristic signals to classify input as Safe or Phishing.

⚙️ Technologies Used

Python

Flask

Scikit-learn

HTML, CSS, JavaScript

SQLite

Machine Learning (ML)

Cybersecurity Heuristics

🚀 Installation & Setup
🔹 Step 1: Install Backend Requirements
cd ai-phishguard-backend
pip install -r requirements.txt

🔹 Step 2: Run AI-PhishGuard Backend
python app.py


The backend server will start locally.

🔹 Step 3: Install Login Page Backend Requirements
cd login_page
cd login
cd backend
pip install -r requirements.txt

🔹 Step 4: Run Login Page Backend
cd login
python -m backend.app

🖥️ Frontend Usage

Open main-frontend/index.html in a browser

Login using the authentication system

Submit URLs or messages for phishing detection

View classification results (Safe / Phishing)

🔐 Key Features

✅ AI-based phishing detection

✅ Multi-signal risk analysis (URL, text, social patterns)

✅ Authentication system

✅ Modular and scalable architecture

✅ Hackathon-ready prototype

📌 Future Enhancements

Email header analysis

Browser extension support

Real-time threat intelligence integration

Model retraining pipeline

Advanced UI dashboards

👨‍💻 Author
Team: NEXUS FORGE

📜 License

This project is created for educational and hackathon purposes.