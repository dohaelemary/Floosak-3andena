# Floosak 3andena | AI Banking Assistant

**An intelligent banking customer support system powered by Natural Language Processing (NLP) and Machine Learning.**

## Project Overview

Floosak 3andena analyzes customer banking inquiries, identifies their intended meaning, and routes them to the appropriate support category through an interactive web interface.

## Key Features

- Banking intent classification.
- Natural language text processing.
- Prediction confidence scores.
- Intelligent customer support routing.
- Interactive Streamlit interface.
- Pre-trained model for real-time predictions.

## Technologies Used

- Python
- Natural Language Processing (NLP)
- Scikit-learn
- Sentence Transformers
- NLTK
- PyTorch
- Pandas & NumPy
- Streamlit
- Jupyter Notebook

## Project Workflow

Customer Input → Text Processing → Intent Classification → Confidence Score → Support Routing

## Project Structure

- `app.py` — Interactive web application.
- `banking_data/` — Training and testing datasets.
- `assets/` — Interface assets.
- `banking_intent_router.joblib` — Trained model.
- `banking_support_intent_router.ipynb` — Model development and evaluation.
- `requirements.txt` — Project dependencies.

## How to Run

```bash
git clone https://github.com/dohaelemary/Floosak-3andena.git
cd Floosak-3andena
pip install -r requirements.txt
python -m streamlit run app.py
```

---

**Floosak 3andena — Making banking support smarter with AI.**
