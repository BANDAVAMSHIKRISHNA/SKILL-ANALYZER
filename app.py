"""
Skill Analyzer System
Author: Banda Vamshikrishna
Year: 2026
Description: A role-based skill analysis web application using Flask
"""


from flask import Flask, render_template, request, jsonify
import csv
import json

app = Flask(__name__)


# ---------------- HOME ----------------
@app.route("/")
def home():
    return render_template("index.html")


# ---------------- ANALYZE SKILLS ----------------
@app.route("/analyze", methods=["POST"])
def analyze():

    role = request.form.get("role", "").strip()
    if not role:
        return jsonify({
            "match_score": 0,
            "required_skills": [],
            "missing_skills": []
        })

    # Optional description text
    text = request.form.get("text", "").lower()

    # Selected skills from checkboxes
    skills_raw = request.form.get("skills", "[]")
    selected_skills = json.loads(skills_raw)

    # Build user skill set
    user_skill_set = set(skill.lower() for skill in selected_skills)

    # Infer skills from text
    inferred_keywords = [
        "python", "sql", "java", "machine learning",
        "deep learning", "statistics", "excel",
        "html", "css", "javascript", "react",
        "node", "docker", "aws", "linux",
        "kubernetes", "ci/cd"
    ]

    for kw in inferred_keywords:
        if kw in text:
            user_skill_set.add(kw)

    # Load required skills for role
    required_skills = []
    with open("skills.csv", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        for row in reader:
            if row["role"].strip() == role:
                required_skills.append(row["skill"])

    # Calculate missing skills
    missing_skills = [
        skill for skill in required_skills
        if skill.lower() not in user_skill_set
    ]

    total = len(required_skills)
    score = int(((total - len(missing_skills)) / total) * 100) if total else 0

    return jsonify({
        "match_score": score,
        "required_skills": required_skills,
        "missing_skills": missing_skills
    })


# ---------------- ROLE SKILLS ----------------
@app.route("/role-skills", methods=["POST"])
def role_skills():

    data = request.get_json()
    role = data.get("role", "").strip()

    skills = {
        "core": [],
        "optional": []
    }

    with open("skills.csv", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        for row in reader:
            if row["role"].strip() == role:
                if row["type"].lower() == "core":
                    skills["core"].append(row["skill"])
                else:
                    skills["optional"].append(row["skill"])

    return jsonify(skills)


# ---------------- RUN ----------------
if __name__ == "__main__":
    app.run(debug=True)
