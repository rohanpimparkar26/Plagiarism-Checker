import pandas as pd
import nltk
from nltk.tokenize import word_tokenize
from nltk.stem import PorterStemmer
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# Download NLTK data (runs only the first time)
nltk.download('punkt')

# Stemming function
ps = PorterStemmer()
def preprocess(text):
    tokens = word_tokenize(text.lower())
    stems = [ps.stem(token) for token in tokens if token.isalpha()]
    return ' '.join(stems)

# Read CSV file
df = pd.read_csv('InterviewBit.csv')   # Must be in same folder
texts = df['Text'].dropna().tolist()

# Preprocess all texts
preprocessed_texts = [preprocess(text) for text in texts]

# Vectorize texts
def vectorize(texts):
    return TfidfVectorizer().fit_transform(texts).toarray()

vectors = vectorize(preprocessed_texts)

# Compare each pair of documents
n = len(preprocessed_texts)
for i in range(n):
    for j in range(i+1, n):
        sim = cosine_similarity([vectors[i], vectors[j]])[0][1]
        print(f'Documents {i} and {j} similarity: {sim}')
