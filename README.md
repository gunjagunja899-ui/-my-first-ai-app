# 🌿 MoodMentor
### AI-Based Employee Wellness Management Platform

MoodMentor is an AI-powered employee wellness support platform designed to help users understand their emotional patterns, monitor stress levels, and explore personalized wellness recommendations.

The application uses Natural Language Processing (NLP), sentiment analysis, and emotion detection to provide insights through an interactive dashboard.

## 🚀 Live Application

**[Open MoodMentor](https://my-first-ai-app-gunja.streamlit.app/)**

## 🎯 Project Objectives

- Analyse users' written feelings and emotions.
- Identify sentiment as Positive or Negative.
- Detect primary emotions using an AI model.
- Provide personalized wellness recommendations.
- Track daily stress levels.
- Display emotional patterns through interactive dashboards.
- Encourage healthy daily wellness activities.

## ✨ Key Features

### 1. User Authentication
- User registration and login.
- Password hashing using bcrypt.

### 2. AI Emotion Analysis
- Text-based emotion detection.
- Sentiment analysis using VADER.
- Emotion classification using a Hugging Face transformer model.
- Model confidence display.

### 3. Emotion History
- Store previous emotion records.
- Track detected emotions over time.

### 4. Analytics Dashboard
- Emotion distribution.
- Sentiment breakdown.
- 30-day emotion trends.
- Personal wellness insights.
- Weekly mood reports.
- Sentiment distribution chart.
- Recommendation feedback chart.

### 5. Personalized Wellness Recommendations
- Emotion-based wellness suggestions.
- Accept and reject recommendation feedback.

### 6. Daily Wellness Action Plan
- Mindfulness activities.
- Walking reminders.
- Hydration goals.
- Screen breaks.
- Gratitude activities.
- Social connection goals.
- Daily progress tracking.

### 7. Daily Stress Tracker
- Self-reported stress level from 1 to 10.
- Optional stress notes.
- Stress history dashboard.
- Average and highest stress levels.
- Stress trend visualization.

## 🛠️ Technology Stack

| Component | Technology |
|---|---|
| Programming Language | Python |
| Frontend | Streamlit |
| Database | Neon PostgreSQL |
| Database Integration | SQLAlchemy |
| Emotion Detection | Hugging Face Transformers |
| NLP Model | DistilBERT Emotion |
| Sentiment Analysis | VADER |
| Data Processing | Pandas |
| Visualizations | Plotly |
| Authentication | bcrypt |
| Deployment | Streamlit Community Cloud |
| Version Control | GitHub |

## 🧠 AI Model

MoodMentor uses:

`bhadresh-savani/distilbert-base-uncased-emotion`

The model helps identify emotions from user-written text.

VADER is used for sentiment classification.

## 🗄️ Database

MoodMentor uses Neon PostgreSQL to store application data, including:

- User accounts.
- Emotion logs.
- Wellness recommendations.
- Daily wellness tasks.
- Stress records.

Database credentials are managed through application secrets and should never be committed to GitHub.

## ⚙️ Installation and Setup

### Prerequisites
- Python 3.11 or compatible version.
- Git.
- A Neon PostgreSQL database.

### Step 1: Clone the repository

```bash
git clone https://github.com/gunjagunja899-ui/-my-first-ai-app.git
```

### Step 2: Open the project folder

```bash
cd -my-first-ai-app
```

### Step 3: Install dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Configure database secrets

Create `.streamlit/secrets.toml` and configure:

```toml
DATABASE_URL = "your_neon_database_connection_string"
```

Never upload this secrets file or expose database credentials publicly.

### Step 5: Run the application

```bash
streamlit run app.py
```

## 🧪 Testing and Validation

The following functionality has been manually checked in the deployed application:

- User login and dashboard access.
- Emotion analysis and classification.
- Emotion history updates.
- Sentiment and emotion dashboards.
- Personalized recommendations.
- Recommendation feedback saving.
- Daily wellness action plan.
- Stress tracking and history dashboard.

**Database performance test:** 500 synthetic test entries were inserted and the total count of 500 was verified in the separate Neon `milestone4-test` branch.

This database test is separate from the application's real user data.

## 🔒 Privacy and Limitations

- User passwords are hashed using bcrypt.
- Database credentials should remain private.
- Users should avoid entering confidential personal or workplace information.
- MoodMentor is a wellness support prototype, not a medical diagnosis or treatment tool.
- AI-generated emotion predictions may not always reflect a user's actual feelings.

## 🔮 Future Enhancements

- Advanced employee wellness analytics.
- Improved personalization.
- Additional reporting and export functionality.
- User feedback-based recommendation improvements.
- Expanded usability and performance testing.

## 👩‍💻 Project Information

**Project Name:** MoodMentor

**Project Title:** AI-Based Employee Wellness Management Platform

**Project Type:** AI / Machine Learning / NLP / Web Application

**Framework:** Streamlit

**Database:** Neon PostgreSQL

**Internship:** Infosys Springboard Internship 7 – Batch 4

---

*Developed as an employee wellness support platform using Python, AI, NLP, and interactive data visualization.*
