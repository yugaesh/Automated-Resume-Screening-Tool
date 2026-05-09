# Automated Resume Screening Tool

## Project Overview

The Automated Resume Screening Tool is a Python-based ATS (Applicant Tracking System) simulation project designed to automate resume evaluation and candidate shortlisting.

The system extracts text from resumes, compares candidate skills with job requirements using NLP techniques, calculates similarity scores, and generates candidate ranking reports automatically.

This project demonstrates how companies use ATS systems to filter resumes efficiently during recruitment.

---

# Industry Relevance

Modern companies receive hundreds of resumes for a single job opening.

Manual screening is:
- time-consuming
- inconsistent
- inefficient

ATS systems automate:
- resume parsing
- keyword matching
- skill extraction
- candidate ranking

This project simulates a real-world ATS workflow using Python and NLP.

---

# Features

- Resume Parsing
- PDF Resume Support
- DOCX Resume Support
- Text Cleaning
- TF-IDF Vectorization
- Cosine Similarity Matching
- Resume Ranking
- Candidate Shortlisting
- CSV Report Generation
- ATS Workflow Simulation

---

# Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming |
| Pandas | Data handling |
| Scikit-learn | NLP similarity |
| pdfplumber | PDF extraction |
| python-docx | DOCX extraction |
| TF-IDF | Text vectorization |
| Cosine Similarity | Resume matching |

---

# Project Workflow

```text
Resume Upload
      ↓
Text Extraction
      ↓
Text Cleaning
      ↓
Skill Matching
      ↓
TF-IDF Vectorization
      ↓
Cosine Similarity
      ↓
Resume Ranking
      ↓
Shortlist / Reject Decision
      ↓
CSV Report Generation
```

---

# Project Structure

```text
Automated-Resume-Screening-Tool/
│
├── resumes/
├── outputs/
├── images/
├── main.py
├── README.md
└── requirements.txt
```

---

# Installation

## Clone Repository

```bash
git clone YOUR_REPOSITORY_LINK
```

---

## Install Required Libraries

```bash
pip install pandas scikit-learn pdfplumber python-docx
```

---

# How to Run

```bash
python main.py
```

---

# Sample Output

| Resume | Score | Status |
|---|---|---|
| resume1.docx | 5.02 | Shortlisted |
| resume2.docx | 2.51 | Rejected |

---

# Screenshots

## Project Structure

![Project Structure](images/project_structure.png)

---

## ATS Python Code

![ATS Code](images/ats_code_1.png)
![ATS Code](images/ats_code_2.png)
![ATS Code](images/ats_code_3.png)
![ATS Code](images/ats_code_4.png)
![ATS Code](images/ats_code_5.png)


---

## Terminal Output

![Terminal Output](images/terminal_output.png)

---

## CSV Report

![CSV Output](images/csv_output.png)

---

# Learning Outcomes

Through this project, I learned:

- Python programming fundamentals
- NLP basics
- Resume parsing
- ATS workflow simulation
- TF-IDF vectorization
- Cosine similarity calculation
- Automation concepts
- GitHub project management

---

# Future Improvements

- Streamlit dashboard
- AI-based semantic search
- Real-time resume upload
- Database integration
- Advanced NLP models
- Skill recommendation system

---

# Author

Yugaesh S

