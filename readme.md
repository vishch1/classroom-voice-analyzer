# AI Classroom Voice Analyzer

An AI-powered application that analyzes classroom audio recordings and generates useful insights such as transcripts, summaries, and sentiment analysis.

This project demonstrates how speech recognition and natural language processing can be used to understand classroom discussions and provide basic analytical insights.

---

## Features

* **Speech-to-Text Transcription**
  Converts classroom audio recordings into text using the Whisper speech recognition model.

* **Automatic Text Summarization**
  Generates a short summary of the classroom discussion.

* **Sentiment Analysis**
  Analyzes the overall sentiment of the classroom conversation to understand the tone of interaction.

* **Simple Web Interface**
  Built using Streamlit for easy interaction and visualization of results.

---

## Tech Stack

* Python
* Streamlit
* Whisper (Speech Recognition)
* NLTK (Text Processing)
* Hugging Face Transformers (Text Summarization)
* FFmpeg (Audio Processing)

---

## Project Structure

```
classroom-voice-analyzer
│
├── app.py         # Main Streamlit application
├── transcribe.py  # Audio transcription using Whisper
├── analyze.py     # Text analysis (summary and sentiment)
│
├── requirements.txt
└── README.md
```

---

## Installation

Clone the repository:

```
git clone https://github.com/yourusername/classroom-voice-analyzer.git
cd classroom-voice-analyzer
```

Install the required dependencies:

```
pip install -r requirements.txt
```

Make sure **FFmpeg** is installed and added to your system PATH.

---

## Running the Application

Start the Streamlit application:

```
streamlit run app.py
```

The application will open in your browser.

---

## How It Works

1. The user uploads a classroom audio file.
2. The system converts the audio into text using the Whisper model.
3. The transcript is processed using NLP techniques.
4. The system generates:

   * A transcript of the classroom discussion
   * A summary of the conversation
   * Sentiment analysis of the discussion

---

## Future Improvements

* Speaker diarization (Teacher vs Student detection)
* Classroom engagement analytics
* Support for multiple Indian languages
* Interactive visualization dashboard

---

## Author

Vishakha Chaudhary
