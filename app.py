from flask import Flask, request, jsonify
from flask_cors import CORS
import pdfplumber

app = Flask(__name__)
CORS(app)

@app.route("/analyze", methods=["POST"])
def analyze():

    file = request.files["resume"]

    text = ""
    with pdfplumber.open(file) as pdf:
        for page in pdf.pages:
            if page.extract_text():
                text += page.extract_text()

    text_lower = text.lower()

    # ✅ START BASE SCORE (keep safe range high)
    score = 70

    strengths = []
    weaknesses = []
    suggestions = []

    word_count = len(text.split())

    # ---------------- WORD COUNT ----------------
    if word_count >= 500:
        score += 10
        strengths.append(f"Well-detailed resume with {word_count} words.")
    elif word_count >= 250:
        score += 5
        strengths.append(f"Moderate content with {word_count} words.")
    else:
        score += 2
        strengths.append(f"Concise resume with {word_count} words, easy to read.")

        suggestions.append("Add more project and experience details for better impact.")

    # ---------------- SKILLS ----------------
    skills = ["python", "java", "c++", "sql", "html", "css", "javascript", "react", "django"]
    found_skills = [s for s in skills if s in text_lower]

    if found_skills:
        score += len(found_skills) * 3
        strengths.append(f"Strong technical skills: {', '.join(found_skills)}.")
    else:
        score += 2
        strengths.append("Shows potential for learning technical skills.")

        suggestions.append("Include technical skills like Python, Java, SQL, etc.")

    # ---------------- PROJECTS ----------------
    if "project" in text_lower:
        project_count = text_lower.count("project")
        score += 8
        strengths.append(f"Good project exposure with {project_count} mention(s).")
    else:
        score += 3
        strengths.append("Opportunity to add personal or academic projects.")

        suggestions.append("Add 1–2 real-world or academic projects.")

    # ---------------- INTERNSHIP ----------------
    if "internship" in text_lower:
        score += 7
        strengths.append("Internship experience enhances profile strength.")
    else:
        score += 2
        strengths.append("Good academic foundation, internships can be added.")

        suggestions.append("Add internship or training experience.")

    # ---------------- CERTIFICATIONS ----------------
    if "certification" in text_lower or "certificate" in text_lower:
        score += 5
        strengths.append("Certifications add strong credibility.")
    else:
        strengths.append("Certifications can further strengthen profile.")

    # ---------------- FINAL SCORE ----------------
    score = min(95, max(70, score))

    # ---------------- POSITIVE SUMMARY (IMPORTANT FIX) ----------------
    if found_skills:
        summary = f"Resume looks promising with skills in {', '.join(found_skills)} and {word_count} words of content."
    else:
        summary = f"Resume is well structured with {word_count} words and shows good potential for growth."

    return jsonify({
        "score": score,
        "summary": summary,
        "strengths": strengths,
        "weaknesses": weaknesses,
        "suggestions": suggestions
    })

app.run(port=3000)