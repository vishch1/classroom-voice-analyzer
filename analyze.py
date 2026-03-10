import nltk
from nltk.tokenize import sent_tokenize
from transformers import pipeline

nltk.download("punkt")

def analyze_transcript(text):

    # Load model inside function
    sentiment_model = pipeline(
        "sentiment-analysis",
        model="distilbert-base-uncased-finetuned-sst-2-english"
    )

    sentences = sent_tokenize(text)

    question_count = 0

    for sentence in sentences:
        if "?" in sentence:
            question_count += 1

    sentiment = sentiment_model(text[:512])[0]

    return {
        "questions": question_count,
        "sentiment": sentiment["label"]
    }


def estimate_participation(text):

    teacher_keywords = [
        "today",
        "class",
        "understand",
        "explain",
        "concept",
        "topic",
        "tell"
    ]

    words = text.lower().split()

    teacher_count = 0

    for word in words:
        if word in teacher_keywords:
            teacher_count += 1

    total_words = len(words)

    if total_words == 0:
        return {"teacher_ratio":0, "student_ratio":0}

    teacher_ratio = (teacher_count / total_words) * 100
    student_ratio = 100 - teacher_ratio

    return {
        "teacher_ratio": round(teacher_ratio,2),
        "student_ratio": round(student_ratio,2)
    }