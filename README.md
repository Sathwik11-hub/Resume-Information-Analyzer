# 📄 Resume Information Extractor

A professional **Streamlit-based Resume Parsing Application** that extracts key candidate details from raw resume text or uploaded resume files and converts them into a structured JSON format.

This project is designed to process **unstructured resumes** and accurately identify important information such as:

* Full Name
* Email Address
* Phone Number
* Skills
* Total Experience (Years)

The system follows a **no hallucination policy** — if data is not present in the resume, it returns:

```json
"not_available"
```

---

# 🚀 Features

✅ Upload Resume Files

* PDF
* DOCX
* TXT

✅ Paste Resume Text Manually

✅ Extract Candidate Details into JSON

✅ Clean and Professional Streamlit UI

✅ Download Extracted Data as JSON

✅ Fast Rule-Based Parsing Using Regex + NLP Logic

✅ Handles Missing Data Gracefully

---

# 🎯 Problem Statement

Given raw resume text, extract structured candidate information without generating fake or missing values.

### Expected Output Schema

```json
{
  "name": "string",
  "email": "string",
  "phone": "string",
  "skills": ["string"],
  "total_experience_years": "number"
}
```

---

# 🛠 Tech Stack

| Technology       | Usage                 |
| ---------------- | --------------------- |
| Python           | Core Programming      |
| Streamlit        | Web Application UI    |
| Regex            | Text Pattern Matching |
| pdfplumber       | PDF Resume Reading    |
| python-docx      | DOCX Resume Reading   |
| Pandas           | Data Handling         |
| spaCy (Optional) | NLP Enhancements      |

---

# 📁 Project Structure

```bash
resume_extractor/
│── app.py
│── extractor.py
│── utils.py
│── requirements.txt
│── README.md
```

---

# ⚙️ Installation Guide

## 1️⃣ Clone Repository

```bash
git clone https://github.com/yourusername/resume-extractor.git
cd resume-extractor
```

## 2️⃣ Create Virtual Environment (Optional)

```bash
python -m venv venv
```

### Activate Environment

**Windows**

```bash
venv\Scripts\activate
```

**Mac/Linux**

```bash
source venv/bin/activate
```

---

## 3️⃣ Install Requirements

```bash
pip install -r requirements.txt
```

---

# ▶️ Run Application

```bash
streamlit run app.py
```

---

# 📄 Supported Resume Formats

| Format | Supported |
| ------ | --------- |
| PDF    | ✅         |
| DOCX   | ✅         |
| TXT    | ✅         |

---

# 🧠 Extraction Logic

The system uses **Regex + Rule-Based NLP** to detect:

## 📌 Name

Usually extracted from the first lines of the resume.

## 📌 Email

Uses regex pattern:

```python
[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-z]{2,}
```

## 📌 Phone Number

Detects:

* 10-digit mobile numbers
* +91 Indian formats

## 📌 Skills

Matches against a predefined skill database:

```python
Python, Java, SQL, Django, Flask,
Machine Learning, Deep Learning,
TensorFlow, PyTorch, AWS, Azure,
Power BI, Tableau, Excel, React,
Node.js, HTML, CSS, JavaScript
```

## 📌 Experience

Detects patterns like:

```text
5 years
3+ years
2.5 years experience
```

Returns numeric value only.

---

# 📘 Example Input

```text
John Doe

Email: john.doe@gmail.com
Phone: 9876543210

Experience:
5 years working with Python and Django

Skills:
Python, Django, SQL, Machine Learning
```

---

# 📘 Example Output

```json
{
  "name": "John Doe",
  "email": "john.doe@gmail.com",
  "phone": "9876543210",
  "skills": [
    "Python",
    "Django",
    "SQL",
    "Machine Learning"
  ],
  "total_experience_years": 5
}
```

---

# 🧪 Test Cases

## ✅ Case 1: Complete Resume

All fields extracted successfully.

## ✅ Case 2: Missing Phone

```json
"phone": "not_available"
```

## ✅ Case 3: No Experience Mentioned

```json
"total_experience_years": "not_available"
```

## ✅ Case 4: No Skills Found

```json
"skills": []
```

---

# 🎨 UI Preview

### Home Page

* Upload Resume
* Paste Resume Text
* Extract Button
* JSON Output
* Download Button

---

# 🔥 Future Enhancements

* Multiple Resume Upload
* CSV Export
* Resume Score Analysis
* ATS Score Checker
* Candidate Ranking System
* Skill Gap Detection
* AI Resume Summarizer

---

# 🧑‍💻 Author

Developed using Python + Streamlit for smart resume parsing and candidate data extraction.

---

# 📜 License

This project is licensed under the MIT License.

---

# ⭐ Support

If you found this useful:

⭐ Star the repository
🍴 Fork the project
📢 Share with others

---

# 📬 Contact

For improvements or collaboration, feel free to connect.

---

# 🚀 Ready to Run

```bash
streamlit run app.py
```
