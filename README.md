# Resume Screening System using NLP

## 📌 Project Overview
This project builds a simple AI-based resume screening system. It analyzes candidate resumes and ranks them based on their similarity to a given job description using Natural Language Processing (NLP) techniques.

## 🚀 Technologies Used
- Python
- Pandas
- Scikit-learn
- TF-IDF Vectorization
- Cosine Similarity

## 📂 Dataset
The dataset contains sample resumes with candidate names and their skills/experience.

Example:

Name | Resume
---- | ------
Rahul | Python machine learning data analysis pandas numpy
Aisha | Java spring boot backend development SQL

## ⚙️ How It Works
1. Load resumes from a CSV file.
2. Convert resume text into numerical features using **TF-IDF Vectorizer**.
3. Compare resumes with a **job description** using **Cosine Similarity**.
4. Rank candidates based on similarity scores.

## ▶️ How to Run the Project

Install required libraries:

```
pip install pandas scikit-learn
```

Run the program:

```
python resume_screening.py
```

## 📊 Output
The system ranks candidates based on their similarity to the job description.

Example Output:

```
Candidate Ranking

Name   Score
John   0.92
David  0.85
Rahul  0.80
Aisha  0.15
Sara   0.05
```

## 👨‍💻 Author
Mohammad Fahad Khan
