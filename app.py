import streamlit as st
import time
from resume_parser import parse_resume
from interviewer import generate_questions, evaluate_answer
from tts import speak

st.set_page_config(page_title="AI Interviewer", layout="centered")

st.title("🤖 AI Virtual Interviewer")

# Avatar section
avatar_container = st.container()
mouth_container = st.empty()

with avatar_container:
    st.image("avatar.jpg", width=220)

def talking_animation(duration=3):
    for _ in range(duration * 2):
        mouth_container.markdown(
            "<div style='text-align:center; font-size:30px;'>🟥</div>",
            unsafe_allow_html=True
        )
        time.sleep(0.3)
        mouth_container.markdown(
            "<div style='text-align:center; font-size:30px;'>⬜</div>",
            unsafe_allow_html=True
        )
        time.sleep(0.3)

st.markdown("### Upload Resume (PDF)")
uploaded_file = st.file_uploader("", type="pdf")

if uploaded_file:
    resume_data = parse_resume(uploaded_file)
    st.success("Resume analyzed successfully")
    st.write("**Detected Skills:**", resume_data["skills"])

    if "questions" not in st.session_state:
        st.session_state.questions = generate_questions(resume_data["skills"])
        st.session_state.q_index = 0
        st.session_state.score = 0

    if st.session_state.q_index < len(st.session_state.questions):
        question = st.session_state.questions[st.session_state.q_index]

        st.markdown("### 🧑‍💼 Interviewer")
        st.write(question)

        # Talking avatar
        talking_animation(2)
        speak(question)

        answer = st.text_area("Your Answer")

        if st.button("Submit"):
            score, feedback = evaluate_answer(answer)
            st.session_state.score += score
            st.info(f"Feedback: {feedback}")
            st.session_state.q_index += 1

    else:
        st.success(f"Interview Completed 🎉\nTotal Score: {st.session_state.score}")
