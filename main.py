import os
import re
import pandas as pd
import pdfplumber
from docx import Document

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# --------------------------------
# JOB DESCRIPTION
# --------------------------------

job_description = """
Looking for candidates with skills in:
Python
SQL
Power BI
Machine Learning
Pandas
Data Analysis
"""

# --------------------------------
# CLEAN TEXT FUNCTION
# --------------------------------

def clean_text(text):

    text = text.lower()

    text = re.sub(r'[^a-zA-Z0-9 ]', '', text)

    return text

# --------------------------------
# READ DOCX FILE
# --------------------------------

def read_docx(file_path):

    doc = Document(file_path)

    full_text = ""

    for para in doc.paragraphs:

        full_text += para.text + " "

    return full_text

# --------------------------------
# READ PDF FILE
# --------------------------------

def read_pdf(file_path):

    text = ""

    with pdfplumber.open(file_path) as pdf:

        for page in pdf.pages:

            extracted = page.extract_text()

            if extracted:
                text += extracted

    return text

# --------------------------------
# READ ALL RESUMES
# --------------------------------

resume_folder = "Resumes"

resume_list = []

for file in os.listdir(resume_folder):

    path = os.path.join(resume_folder, file)

    if file.endswith(".docx"):

        text = read_docx(path)

    elif file.endswith(".pdf"):

        text = read_pdf(path)

    else:
        continue

    cleaned = clean_text(text)

    resume_list.append({
        "name": file,
        "text": cleaned
    })

# --------------------------------
# TF-IDF PROCESS
# --------------------------------

documents = [clean_text(job_description)]

for resume in resume_list:

    documents.append(resume["text"])

vectorizer = TfidfVectorizer()

matrix = vectorizer.fit_transform(documents)

job_vector = matrix[0]

resume_vectors = matrix[1:]

# --------------------------------
# CALCULATE SIMILARITY
# --------------------------------

scores = cosine_similarity(job_vector, resume_vectors)

# --------------------------------
# CREATE RESULTS
# --------------------------------

results = []

for i in range(len(resume_list)):

    score = round(scores[0][i] * 100, 2)

    if score >= 5:

        status = "Shortlisted"

    else:

        status = "Rejected"

    results.append({
        "Resume": resume_list[i]["name"],
        "Score": score,
        "Status": status
    })

# --------------------------------
# CREATE DATAFRAME
# --------------------------------

df = pd.DataFrame(results)

df = df.sort_values(by="Score", ascending=False)

# --------------------------------
# PRINT RESULTS
# --------------------------------

print("\nResume Screening Results\n")

print(df)

# --------------------------------
# SAVE CSV REPORT
# --------------------------------

df.to_csv("outputs/results.csv", index=False)

print("\nCSV report generated successfully!")