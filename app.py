import streamlit as st
import openai

# Configuration for Edexcel-specific marking
st.title("Edexcel AI Marker")
subject = st.selectbox("Select Subject", ["Maths", "English"])
student_answer = st.text_area("Paste your answer/working out here:")

def mark_work(answer, subject):
    # This is where the 'magic' happens
    client = openai.OpenAI(api_key="YOUR_OPENAI_API_KEY")
    
    prompt = f"""
    You are an expert Edexcel examiner. 
    Subject: {subject}.
    Mark the following student response based on official Edexcel criteria.
    Provide: 1. A mark/score. 2. Feedback on methodology. 3. Correct steps if wrong.
    Student Answer: {answer}
    """
    
    response = client.chat.completions.create(
        model="gpt-4o",
        messages=[{"role": "system", "content": prompt}]
    )
    return response.choices[0].message.content

if st.button("Grade My Work"):
    if student_answer:
        result = mark_work(student_answer, subject)
        st.write("### Feedback:")
        st.write(result)
