# 📊 Skill Analyzer Web Application

A **role-based skill analysis web application** that helps users evaluate their readiness for specific job roles by comparing their skills against predefined role requirements and identifying missing skills.

This project is designed for **college submission, internships, and placement demonstrations**.

---

## 🚀 Features

- 🔹 Two modes of operation:
  - **Analyze My Skills**
  - **View Skills for a Job Role**
- 🔹 Role-based skill requirements stored in CSV
- 🔹 Automatic readiness score calculation
- 🔹 Clear identification of missing skills
- 🔹 Clean, professional dark-themed UI
- 🔹 Simple and easy-to-explain workflow

---

## 🧠 How It Works

1. User selects a **job role**
2. User selects their **current skills** using checkboxes
3. Optional description can be added for extra context
4. The system:
   - Reads required skills for the role from `skills.csv`
   - Compares them with user-selected skills
   - Calculates a **readiness score**
   - Displays **missing skills**
5. User can also directly view **required skills for any job role**

---

## 🛠️ Tech Stack

- **Backend:** Python, Flask  
- **Frontend:** HTML, CSS, JavaScript  
- **Data Source:** CSV (role–skill mapping)  
- **IDE:** VS Code  

---

## 📁 Project Structure

SKILL-ANALYZER/
│
├── app.py # Flask backend
├── skills.csv # Role–skill mapping dataset
├── requirements.txt # Project dependencies
│
├── templates/
│ └── index.html # Frontend HTML
│
├── static/
│ └── style.css # Application styling
│
└── README.md # Project documentation

---

## 👨‍💻 Author

**Banda Vamshikrishna**  
B.Tech – Computer Science Engineering (AI)  
Skill Analyzer Project (2026)
