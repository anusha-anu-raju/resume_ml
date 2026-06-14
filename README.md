# Resume Screening System using BERT and Streamlit

This project is a resume screening application built with Streamlit and Sentence-BERT. It extracts text from uploaded PDF resumes, computes similarity between resumes and a job description, and provides skill matching and candidate ranking.

## Project Structure

```
Resume-Screening-System/
│
├── app.py
├── requirements.txt
├── resumes/
├── job_descriptions/
├── model/
├── utils.py
└── README.md
```

## Installation

1. Create a Python virtual environment.
2. Install dependencies:

```bash
pip install -r requirements.txt
```

## Usage

Run the app with Streamlit:

```bash
streamlit run app.py
```

Upload one or more resume PDFs and paste a job description in the app.

## Features

- PDF resume text extraction using `PyPDF2`
- Resume and job description similarity scoring with Sentence-BERT
- Skill detection and missing skill highlights
- Experience and education extraction via regex and keyword search
- Candidate ranking and feedback summary

## Notes

- Add resume PDFs to the `resumes/` folder for offline storage or sample management.
- Add job descriptions to the `job_descriptions/` folder for later reference.
- The `model/` folder is reserved for saved or custom transformer models if you want to deploy locally.
