# 📄 Plagiarism Checker using Python (CSV-Based)

## 🔍 Project Overview
This project is a **simple and cost-effective plagiarism checker** built using **Python** and basic **Natural Language Processing (NLP)** techniques.  
It compares multiple pieces of text from a **CSV file** and calculates their similarity scores using **TF-IDF** and **Cosine Similarity**.

This tool can be used to detect potential plagiarism in essays, assignments, or articles.

---

## ✨ Features
- Reads text from a CSV file (`InterviewBit.csv`).
- Uses **NLTK** for:
  - Tokenization
  - Stemming (Porter Stemmer)
- Vectorizes text using **TF-IDF**.
- Calculates **Cosine Similarity** between each pair of documents.
- Outputs similarity scores (0 → no similarity, 1 → identical).

---

## 📂 Project Structure
Week_4/
│-- main.py # Main Python script to run the plagiarism checker
│-- InterviewBit.csv # Input CSV containing texts to compare
│-- requirements.txt # Python dependencies
│-- README.md # Project documentation (this file)


---

## 📦 Requirements
- Python 3.8+
- pandas
- nltk
- scikit-learn

You can install dependencies via:
pip install -r requirements.txt

text
Or manually:
pip install pandas nltk scikit-learn

---

## 📥 Input Format
The `InterviewBit.csv` file should contain:
- **A single column named `Text`**
- Each row: one document/sentence to compare.

Example:
Text
Cats climb tall trees in the park.
Trees have many green leaves during summer.
Cats love to drink warm milk in the evening.


---

## ⚙️ How to Run
1. Place `main.py` and `InterviewBit.csv` in the **same folder**.
2. Open a terminal in that folder and run:
python main.py


---

## 🖥️ Output
Example output:
Documents 0 and 1 similarity: 0.0611
Documents 0 and 2 similarity: 0.2606
Documents 1 and 2 similarity: 0.0

- **Closer to `1.0`** → more similar (possible plagiarism)
- **Closer to `0.0`** → almost no similarity

---

## 🛠️ How It Works (Internals)
1. **Read the data** → load CSV into a Python list.
2. **Preprocess with NLTK** → lowercase, tokenize, remove non-alphabetic words, stem.
3. **Vectorize with TF-IDF** → turn text into numerical arrays.
4. **Calculate Cosine Similarity** → compare all document pairs.
5. **Display Results** → print similarity percentages.

---

## 📌 Possible Improvements
- Highlight only pairs above a certain similarity threshold.
- Output results to a CSV or Excel instead of console.
- Support direct text file input (`.txt`) in addition to CSV.
- Use advanced NLP embeddings (BERT, spaCy) for better accuracy.

---

## 📜 License
This project is open-source. You are free to modify and use it for educational purposes.

---

## 👨‍💻 Author
Developed by *[Rohan Pimparkar]*
