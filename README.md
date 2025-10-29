# Gov_project

🏛️ MGNREGA Performance Dashboard


📖 Overview

This project is a data-driven web application built to visualize and analyze the performance of the Mahatma Gandhi National Rural Employment Guarantee Act (MGNREGA) scheme across different districts.

The goal of this project is to make government performance data more accessible, easy to understand, and citizen-friendly, especially for users in local languages like Hindi.

🌐 Live Demo

🔗 Hosted URL: https://gov-project-ai3j.onrender.com

🎥 Project Walkthrough

📽️ Loom Video Link: https://www.loom.com/share/2e47a11b47e642038489b2558f16e6e8

🧩 Features

🗂️ District Selection Page – Simple dropdown to select any district.

📊 Performance Dashboard – Displays recent performance metrics like:

Average days of employment per household

Total expenditure (in crores)

Financial year and month-wise trends

🔊 Audio Guidance in Hindi – Helps users understand the dashboard in their own language.

⚙️ Database Integration – SQLite database stores cleaned and pre-processed data.

🧠 Data Sorting – Automatically shows latest 6 months’ data for each district.

🌱 Clean UI Design – Minimal, mobile-friendly interface with soft green tones.

🏗️ Tech Stack
Component	Technology Used
Frontend	HTML, CSS, JavaScript, Jinja2
Backend	Flask (Python)
Database	SQLite
Data Handling	Pandas
Deployment	Render
Audio Support	Custom Hindi audio (MP3) via <audio> tag


🧮 Dataset

The dataset used is derived from MGNREGA public performance data, cleaned and formatted using Pandas.
Key fields include:

District Name

Financial Year

Month

Total Expenditure

Average Days of Employment

A caching script (create_cache_db.py) preprocesses CSV data and stores it in a local SQLite database (mgnrega_data.db).

🚀 How to Run Locally
# 1️⃣ Clone the repository
git clone https://github.com/your-username/mgnrega-performance-dashboard.git
cd mgnrega-performance-dashboard

# 2️⃣ Install dependencies
pip install -r requirements.txt

# 3️⃣ Run the setup script to generate the database
python create_cache_db.py

# 4️⃣ Start the Flask app
python app.py


Now open your browser at http://127.0.0.1:5000/

👩‍💻 Author

Samiya
Built as part of the Tech for Good Government Project (2025) 
