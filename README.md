# 🤖 Customer Support NLP Intelligence

An end-to-end **Natural Language Processing application** that analyzes customer support messages and converts unstructured text into actionable support intelligence.

The platform combines **Hugging Face Transformers, FastAPI, PyTorch, and Streamlit** to perform sentiment analysis, classify customer intent, detect urgency, extract keywords, and automatically route requests to the appropriate support team.

---

## 🚀 Features

- 🧠 Sentiment Analysis using Hugging Face Transformers
- 🎯 Customer Intent Classification
- 🚨 Urgency Detection
- 🔑 Keyword Extraction
- 🔀 Intelligent Support Team Routing
- ⚡ FastAPI REST API
- 🖥️ Interactive Streamlit Dashboard
- 📄 Swagger / OpenAPI Documentation
- 🧪 Automated Testing with PyTest
- 📦 Structured JSON API Responses

---

## 🧠 Example

### Input

```text
I've been charged twice for my subscription and nobody has responded.
```

### NLP Output

```json
{
  "sentiment": "negative",
  "intent": "billing_issue",
  "urgency": "high",
  "keywords": [
    "charged twice",
    "subscription",
    "nobody responded"
  ],
  "recommended_team": "Billing Support"
}
```

The application identifies the customer's negative sentiment, recognizes the message as a billing issue, detects high urgency, extracts relevant keywords, and routes the request to **Billing Support**.

---

## 🏗️ Architecture

```text
Customer Message
       │
       ▼
Streamlit Dashboard
       │
       ▼
FastAPI REST API
       │
       ▼
NLP Processing Pipeline
       │
       ├── Sentiment Analysis
       ├── Intent Classification
       ├── Urgency Detection
       ├── Keyword Extraction
       └── Support Routing
       │
       ▼
Structured JSON Response
```

---

## 🛠️ Technology Stack

| Layer | Technologies |
|---|---|
| Programming | Python |
| API | FastAPI, Uvicorn |
| NLP | Hugging Face Transformers |
| Deep Learning Runtime | PyTorch |
| Validation | Pydantic |
| Frontend | Streamlit |
| Testing | PyTest |
| API Documentation | Swagger / OpenAPI |
| Version Control | Git, GitHub |

---

## 📂 Project Structure

```text
customer-support-nlp/
│
├── app/
│   ├── __init__.py
│   ├── main.py
│   ├── models.py
│   └── nlp.py
│
├── data/
│   └── sample_requests.json
│
├── tests/
│   ├── conftest.py
│   └── test_nlp.py
│
├── assets/
│   ├── screenshots/
│   │   ├── swagger-analyze-request.png
│   │   └── swagger-analyze-response.png
│   │
│   └── videos/
│       └── customer-support-nlp-demo.mp4
│
├── streamlit_app.py
├── requirements.txt
├── README.md
├── LICENSE
└── .gitignore
```

---

## 🔄 NLP Workflow

```text
Raw Customer Message
        ↓
Text Processing
        ↓
Transformer Sentiment Analysis
        ↓
Intent Classification
        ↓
Urgency Detection
        ↓
Keyword Extraction
        ↓
Support Team Routing
        ↓
Structured API Response
```

Sentiment analysis uses a pretrained Hugging Face Transformer model. The current intent, urgency, keyword extraction, and routing components use deterministic classification/routing logic.

---

## ⚡ API Endpoints

### Health Check

```http
GET /health
```

### Analyze Customer Message

```http
POST /analyze
```

Request:

```json
{
  "message": "I've been charged twice for my subscription and nobody has responded."
}
```

Response:

```json
{
  "sentiment": "negative",
  "intent": "billing_issue",
  "urgency": "high",
  "keywords": [
    "charged twice",
    "subscription",
    "nobody responded"
  ],
  "recommended_team": "Billing Support"
}
```

---

## 📸 API Demo

### Customer Message Analysis

![Swagger Analyze Request](assets/screenshots/swagger-analyze-request.png)

### NLP Response

![Swagger Analyze Response](assets/screenshots/swagger-analyze-response.png)

---

## 🎥 Streamlit Application Demo

The project includes a recorded demonstration of the interactive Streamlit application.

[▶ Watch the Customer Support NLP Demo](assets/videos/customer-support-nlp-demo.mp4)

The dashboard allows users to enter a customer message and view:

- Sentiment
- Intent
- Urgency
- Extracted Keywords
- Recommended Support Team
- Complete JSON Response

---

## 💻 Run Locally

### 1. Clone Repository

```bash
git clone https://github.com/gireeshvuyyuru501-design/customer-support-nlp-intelligence.git
cd customer-support-nlp-intelligence
```

### 2. Create Virtual Environment

```bash
python -m venv .venv
```

Windows:

```powershell
.\.venv\Scripts\Activate.ps1
```

### 3. Install Dependencies

```bash
python -m pip install -r requirements.txt
```

---

## ⚡ Start FastAPI

```bash
python -m uvicorn app.main:app --reload
```

Swagger UI:

```text
http://127.0.0.1:8000/docs
```

---

## 🖥️ Start Streamlit Dashboard

Keep FastAPI running and open another terminal:

```bash
streamlit run streamlit_app.py
```

Streamlit will normally be available at:

```text
http://localhost:8501
```

---

## 🧪 Run Tests

```bash
python -m pytest -v
```

Tests validate core NLP classification and routing behavior.

---

## 🎯 Use Cases

This architecture can be extended for:

- Customer service ticket classification
- Support ticket prioritization
- Billing issue detection
- Technical support routing
- Customer sentiment monitoring
- Help-desk automation
- Contact-center analytics
- Customer experience intelligence

---

## 🔮 Future Enhancements

- Transformer-based intent classification
- Named Entity Recognition (NER)
- Multi-label text classification
- Multilingual customer support
- Confidence scores
- PostgreSQL ticket persistence
- Docker containerization
- Cloud deployment
- Real-time analytics dashboard
- Model monitoring and evaluation

---

## 👨‍💻 Author

**Girish V**

AI/ML Engineer | Generative AI | NLP | Agentic AI | Python

GitHub:  
https://github.com/gireeshvuyyuru501-design

LinkedIn:  
https://www.linkedin.com/in/girish-genai-engineer

---

## 📄 License

This project is licensed under the **MIT License**.