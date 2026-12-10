
import os
import time
from sqlalchemy import create_engine, text
from transformers import pipeline
from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer

DATABASE_URL = os.environ.get("TEST_DATABASE_URL")

if not DATABASE_URL:
    raise RuntimeError("TEST_DATABASE_URL secret is missing.")

engine = create_engine(DATABASE_URL, pool_pre_ping=True)

samples = [
    "I feel happy and confident today.",
    "I am worried and stressed about work.",
    "I feel angry and frustrated.",
    "I feel calm and relaxed.",
    "I am excited about my future."
]

print("Loading emotion model...")
model = pipeline(
    "text-classification",
    model="bhadresh-savani/distilbert-base-uncased-emotion"
)
analyzer = SentimentIntensityAnalyzer()

start = time.perf_counter()
completed = 0

try:
    with engine.connect() as connection:
        transaction = connection.begin()

        try:
            user_id = connection.execute(
                text("SELECT id FROM app_users LIMIT 1")
            ).scalar()

            if user_id is None:
                raise RuntimeError(
                    "No test user exists. Create a test user in the test branch first."
                )

            for i in range(500):
                journal = samples[i % len(samples)]

                prediction = model(journal)[0]
                emotion = prediction["label"].lower()

                compound = analyzer.polarity_scores(journal)["compound"]
                sentiment = (
                    "Positive" if compound >= 0.05
                    else "Negative" if compound <= -0.05
                    else "Neutral"
                )

                connection.execute(
                    text("""
                        INSERT INTO app_logs
                        (user_id, journal, sentiment, emotion)
                        VALUES (:uid, :journal, :sentiment, :emotion)
                    """),
                    {
                        "uid": user_id,
                        "journal": journal,
                        "sentiment": sentiment,
                        "emotion": emotion
                    }
                )

                completed += 1

        finally:
            transaction.rollback()

    elapsed = time.perf_counter() - start

    print("Entries processed:", completed)
    print(f"Total time: {elapsed:.2f} seconds")
    print(f"Average per entry: {elapsed / completed:.3f} seconds")

    if elapsed < 120:
        print("PASS: 500 entries processed in under 2 minutes.")
    else:
        print("NOT MET: Processing took 2 minutes or longer.")

finally:
    engine.dispose()

