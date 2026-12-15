# AI Customer Support Chatbot

## 1. Project Overview

The AI Customer Support Chatbot is a Python-based application that answers customer questions automatically using Natural Language Processing (NLP) and Machine Learning techniques.

The chatbot uses TF-IDF vectorization and Cosine Similarity to identify the most relevant FAQ and return an appropriate answer.

## 2. Technologies Used

- Python
- Machine Learning
- Natural Language Processing (NLP)
- Pandas
- Scikit-learn
- NLTK
- Streamlit
- Pytest
- pytest-html
- Git and GitHub

## 3. Project Features

- Automated customer support responses
- FAQ-based question answering
- Text preprocessing
- Lowercase conversion
- Punctuation removal
- Stop-word removal
- Stemming
- TF-IDF vectorization
- Cosine similarity matching
- Greeting detection
- Unknown-question handling
- Automated testing using Pytest
- HTML test reports
- Streamlit web interface

## 4. Project Structure

```text
ai-customer-support-chatbot/
│
├── data/
│   └── faqs.csv
│
├── tests/
│   └── test_chatbot.py
│
├── reports/
│   └── report.html
│
├── app.py
├── chatbot.py
├── train_model.py
├── requirements.txt
├── README.md
└── .gitignore
```

## 5. Installation

Clone the project:

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

Move into the project directory:

```bash
cd ai-customer-support-chatbot
```

Create a virtual environment:

```bash
python -m venv venv
```

Activate it on Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

Install dependencies:

```bash
python -m pip install -r requirements.txt
```

## 6. Run the Chatbot

Run the terminal chatbot:

```bash
python chatbot.py
```

Run the Streamlit application:

```bash
python -m streamlit run app.py
```

## 7. Run Automated Tests

Execute:

```bash
python -m pytest -v
```

Generate HTML test report:

```bash
python -m pytest -v --html=reports/report.html --self-contained-html
```

## 8. Machine Learning Approach

The chatbot uses:

1. Text preprocessing
2. Stop-word removal
3. Stemming
4. TF-IDF vectorization
5. Cosine similarity
6. FAQ response retrieval

## 9. Testing

The project includes automated test cases for:

- Order tracking
- Refund information
- Product returns
- Payment methods
- Greetings
- Unknown questions
- Empty questions
- Text preprocessing
- Delivery information
- Business hours

## 10. Future Enhancements

- Integration with an LLM API
- Improved semantic search
- Database integration
- User authentication
- Cloud deployment
- More advanced NLP capabilities

## 11. Author

AI Customer Support Chatbot – Python and Machine Learning Project.
