# 🌾 AgroMind — AI Crop & Farm Decision Support Platform

AgroMind is a full-stack agricultural decision-support platform combining **Scikit-learn crop recommendations**, **real-time OpenWeatherMap integration**, and a **LangChain-powered agricultural assistant** running on **Groq Cloud LPUs** with dynamic farm context injection.

---

## 🚀 Key Features

1. **Automated ML Crop Recommendation Pipeline**:
   - Benchmarks 5 Scikit-learn classifiers (Random Forest, Decision Tree, SVM, KNN, Logistic Regression) using a stratified 80/20 split (`random_state=42`) and leakage-free `StandardScaler`.
   - Trained on **600 localized Bhopal samples across 12 crops** (`ml/data/bhopal_crop_recommendation.csv`), automatically promoting the highest weighted-F1 model — currently **Logistic Regression** (**87.5% accuracy, 0.8710 weighted F1**).
   - Served via an `mtime`-aware hot-reloading `ModelLoader` singleton (`backend/app/ml/model_loader.py`).
   - Returns `predict_proba` confidence scores and rule-based agronomic explanations.

2. **Context-Aware AI Assistant (LangChain LCEL & Groq)**:
   - Built with **LangChain (`ChatPromptTemplate | ChatGroq`)** and **Groq Cloud LPUs**.
   - Dynamically injects farm profile, soil chemistry ($N, P, K$, pH), and live weather context into the system prompt.
   - Maintains rolling conversation memory via `MessagesPlaceholder` (last 6 messages).
   - Includes a **4-model fallback cascade** (`openai/gpt-oss-120b`, `qwen/qwen3.8-27b`, `llama-3.3-70b-versatile`, `llama-3.1-8b-instant`), API key format checks, and graceful demo-mode fallback when no Groq key is set.

3. **Live Weather & Irrigation Advisory**:
   - Asynchronous `httpx` integration with OpenWeatherMap API (5s timeout + mock fallback).
   - 3-tier rule-based irrigation advisory engine (`SKIP`, `IRRIGATE_NOW`, `SCHEDULED`).

4. **Decoupled Full-Stack Architecture**:
   - **Frontend**: React 18, Vite, React Router, Axios, Lucide React icons, glassmorphism UI, and floating AI chat widget.
   - **Backend**: FastAPI, Pydantic, SQLAlchemy ORM (SQLite default / PostgreSQL via `DATABASE_URL`).
   - **Auth Models & Endpoints**: `/api/auth/register` and `/api/auth/login` with `passlib[bcrypt]` and HS256 JWT (`python-jose`).

---

## 📊 ML Benchmark Results (`bhopal_crop_recommendation.csv`)

Dataset: **600 rows, 12 balanced crops (50 samples each), 7 features** (`N`, `P`, `K`, `temperature`, `humidity`, `ph`, `rainfall`), 0 nulls, 0 duplicates. Split: stratified 80/20 (`random_state=42`).

| Model | Feature Scaling | Accuracy | Precision (Weighted) | Recall (Weighted) | F1-Score (Weighted) | Status |
| :--- | :--- | :---: | :---: | :---: | :---: | :--- |
| **Logistic Regression** (`max_iter=1000`) | `StandardScaler` | **87.50%** | **0.8768** | **0.8750** | **0.8710** | **Selected (Production)** |
| Random Forest (`n_estimators=100`) | None | 85.00% | 0.8688 | 0.8500 | 0.8459 | Benchmarked |
| SVM (`SVC`) | `StandardScaler` | 83.33% | 0.8574 | 0.8333 | 0.8260 | Benchmarked |
| KNN (`n_neighbors=3`) | `StandardScaler` | 78.33% | 0.8186 | 0.7833 | 0.7839 | Benchmarked |
| Decision Tree | None | 75.00% | 0.7589 | 0.7500 | 0.7492 | Benchmarked |

Crops covered: `blackgram`, `gram`, `greengram`, `guava`, `maize`, `mustard`, `pea`, `pigeonpeas`, `rice`, `sesame`, `soybean`, `wheat`.

---

## 🛠️ Technology Stack

| Layer | Technologies |
| :--- | :--- |
| **Frontend** | React 18, Vite, React Router, Axios, Lucide React |
| **Backend** | FastAPI, Uvicorn, Pydantic, SQLAlchemy ORM |
| **Database** | SQLite (local default), PostgreSQL 15 (via `DATABASE_URL` / Compose) |
| **AI / LLM Orchestration** | LangChain (LCEL), `langchain-groq`, Groq Cloud API |
| **Machine Learning** | Scikit-learn, Joblib, NumPy, Pandas |
| **External APIs** | OpenWeatherMap API, Groq Cloud API |
| **Auth** | `passlib[bcrypt]`, `python-jose` (HS256 JWT) |
| **Container Config** | Docker Compose (`docker-compose.yml`) |

---

## 🔌 API Endpoints

| Method | Endpoint | Description |
| :--- | :--- | :--- |
| `GET` | `/` | Health / online status check |
| `POST` | `/api/auth/register` | Register a new user account |
| `POST` | `/api/auth/login` | Authenticate user and issue JWT bearer token |
| `POST` | `/api/recommendations/crop` | Predict optimal crop with confidence & agronomic explanations |
| `GET` | `/api/weather/current?city=Bhopal` | Fetch live OpenWeatherMap data + irrigation advisory |
| `POST` | `/api/chat/message` | Context-aware LangChain + Groq agricultural assistant |

---

## ⚙️ Quickstart & Setup

### 1. Train / Refresh ML Model (Optional)
```bash
cd ml
python train.py
```
Artifacts (`crop_model.joblib`, `scaler.joblib`) are saved to `ml/models/` and copied to `backend/app/ml/`.

### 2. Backend Setup
```bash
cd backend

# Install dependencies
pip install -r requirements.txt

# Copy env template and configure keys in backend/.env:
# GROQ_API_KEY=gsk_your_groq_key_here
# OPENWEATHER_API_KEY=your_openweather_key_here
cp .env.example .env

# Start FastAPI server
python -m uvicorn app.main:app --reload --port 8000
```

Interactive OpenAPI docs are available at `http://localhost:8000/docs`.

### 3. Frontend Setup
```bash
cd frontend

# Install packages
npm install

# Start Vite dev server
npm run dev
```

Visit `http://localhost:5173` to explore the dashboard and interact with the **AgroMind Assistant** widget.

---

## 🚧 Known Gaps & Planned Improvements

- Bundle `StandardScaler` + winning classifier in a single `sklearn.pipeline.Pipeline` to guarantee train/serve scaling parity and atomic hot reloads.
- Persist recommendations to the `recommendations` table, expose `/api/farms` and `/api/recommendations/history`, and enforce JWT `get_current_user` on protected routes.
- Lift live soil & weather state in `frontend/src/App.jsx` into `ChatWidget` (and strip the current user message from `history` to avoid duplication).
- Recalibrate rule-based explanation thresholds and `SoilMetricsForm` default rainfall (`202` mm) for the Bhopal dataset range (`350.7–1176.6` mm), or replace rules with model `coef_`/SHAP attributions.
- Add `backend/Dockerfile` and `frontend/Dockerfile` to complete the `docker-compose.yml` build setup.
- Expand LLM fallback handling from `404`/`model_not_found` to also catch `429` rate limits and timeouts, and tighten CORS origins for production.
