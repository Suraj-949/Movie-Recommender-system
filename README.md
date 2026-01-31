🎬 Movie Recommendation System

A content-based movie recommender system built using Python, NLP, and cosine similarity, with a simple Streamlit web interface.

This project focuses on recommendation logic and ML workflow.

🚀 Features

Content-based movie recommendations

Uses NLP techniques for text vectorization

Cosine similarity for finding similar movies

Simple and interactive Streamlit UI

Clean separation between training and inference

🧠 How It Works (High Level)

Movie metadata is preprocessed and combined into a single text feature

Text is vectorized using NLP techniques

Similarity between movies is calculated using cosine similarity

Given a movie name, the system recommends similar movies


⚠️ Note on Large Files & Deployment

This project uses a cosine similarity matrix and vector embeddings which are intentionally not committed to the repository due to their large size.


🧪 Training Workflow

Model training, preprocessing, and experimentation were done in a Jupyter Notebook

Generated artifacts (like vectors or similarity matrices) are exported locally and consumed by the app


🖥️ Running the App Locally
1️⃣ Install dependencies
pip install -r requirements.txt

2️⃣ Run Streamlit app
streamlit run app.py


📌 Tech Stack

Python

Pandas, NumPy

Scikit-learn

NLP (CountVectorizer)

Streamlit
