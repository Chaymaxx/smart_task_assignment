import streamlit as st
import pandas as pd
from sentence_transformers import SentenceTransformer, util

@st.cache_resource
def load_model():
    return SentenceTransformer("all-MiniLM-L6-v2")

@st.cache_data
def load_data():
    return pd.read_csv("/home/chayma/smart_task_assignment/data/python_interview_questions_500.csv")

df = load_data()
model = load_model()

texts = (df['question'] + " " + df['answer']).tolist()
embeddings = model.encode(texts, convert_to_tensor=True)

def is_greeting(text):
    greetings = ["hi", "hello", "salut", "hey", "bonjour"]
    return text.lower().strip() in greetings

def get_answer(user_input, threshold=0.5):
    query_emb = model.encode(user_input, convert_to_tensor=True)
    cos_scores = util.cos_sim(query_emb, embeddings)[0]

    top_score = cos_scores.max().item()
    top_idx = cos_scores.argmax().item()

    if top_score < threshold:
        return " I am not sure about this question. Please ask a Python-related question."

    return df.iloc[top_idx]['answer']




if 'chat_history' not in st.session_state:
    st.session_state.chat_history = []

user_input = st.text_input("Pose ta question")



if st.button("Envoyer"):
    if is_greeting(user_input):
        answer = "Hello 👋 Ask me a Python question!"
    else:
        answer = get_answer(user_input)

    st.session_state.chat_history.append((user_input, answer))

for q, a in st.session_state.chat_history:
    st.markdown(f"**User:** {q}")
    st.markdown(f"**Bot:** {a}")
