# AI Resume Analyzer 🚀

## 📌 Project Overview
This is a simple AI-powered Resume Analyzer web application that allows users to upload a resume (PDF) and get structured feedback including score, strengths, weaknesses, missing skills, and improvement suggestions.

---

## ✨ Features
- Upload resume (PDF)
- Extract text using pdfplumber
- Analyze resume content
- Generate score (0–100)
- Show strengths
- Show weaknesses
- Show missing skills
- Give improvement suggestions

---

## 🛠️ Tech Stack
- Frontend: HTML, CSS, JavaScript
- Backend: Python (Flask)
- PDF Parsing: pdfplumber
- API Communication: Flask-CORS

---

## ⚙️ How It Works
1. User uploads resume (PDF)
2. Backend extracts text using pdfplumber
3. Text is analyzed using rule-based logic
4. Score, strengths, weaknesses, and suggestions are generated
5. Results are displayed on frontend

---

## 🚀 How to Run the Project

### Step 1: Install dependencies
```bash
pip install -r requirements.txt