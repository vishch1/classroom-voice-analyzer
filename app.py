import streamlit as st
from transcribe import transcribe_audio
from analyze import analyze_transcript, estimate_participation

st.title("AI Classroom Voice Analyzer")

st.write("Upload classroom audio to analyze engagement.")

audio_file = st.file_uploader(
    "Upload Audio File",
    type=["mp3","wav","m4a"]
)

if audio_file is not None:

    with open("temp_audio.mp3","wb") as f:
        f.write(audio_file.read())

    st.info("Transcribing audio...")

    transcript = transcribe_audio("temp_audio.mp3")

    st.subheader("Transcript")
    st.write(transcript)

    st.info("Analyzing classroom engagement...")

    insights = analyze_transcript(transcript)

    participation = estimate_participation(transcript)

    st.subheader("Insights")

    st.write("Questions asked:", insights["questions"])

    st.write("Class Sentiment:", insights["sentiment"])

    st.write("Teacher Speaking Ratio:", participation["teacher_ratio"], "%")

    st.write("Student Speaking Ratio:", participation["student_ratio"], "%")