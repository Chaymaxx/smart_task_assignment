import streamlit as st
import pandas as pd
from sentence_transformers import SentenceTransformer, util

st.set_page_config(page_title="Interview Trainer + Chatbot", layout="wide")
st.title("Interview Question Platform + Chatbot")

# ---------------------------
# LOAD DATA & MODEL
# ---------------------------
@st.cache_data
def load_data():
    return pd.read_csv("data/python_interview_questions_500.csv")

@st.cache_resource
def load_model():
    return SentenceTransformer("all-MiniLM-L6-v2")

df = load_data()
model = load_model()

texts = (df["question"] + " " + df["answer"]).tolist()
embeddings = model.encode(texts, convert_to_tensor=True)

# ---------------------------
# SIDEBAR FILTERS
# ---------------------------
st.sidebar.header("Filters")

topics = ["All"] + sorted(df["topic"].dropna().unique().tolist())
difficulties = ["All"] + sorted(df["difficulty"].dropna().unique().tolist())

selected_topic = st.sidebar.selectbox("Select Topic", topics)
selected_difficulty = st.sidebar.selectbox("Select Difficulty", difficulties)

# ---------------------------
# FILTER DATA
# ---------------------------
filtered_df = df.copy()

if selected_topic != "All":
    filtered_df = filtered_df[filtered_df["topic"] == selected_topic]

if selected_difficulty != "All":
    filtered_df = filtered_df[filtered_df["difficulty"] == selected_difficulty]

filtered_df = filtered_df.reset_index(drop=True)

st.sidebar.write(f"Questions disponibles : {len(filtered_df)}")

# ---------------------------
# SESSION STATE FOR QUESTION NAV
# ---------------------------
if "q_index" not in st.session_state:
    st.session_state.q_index = 0

if st.session_state.get("last_topic") != selected_topic or st.session_state.get("last_diff") != selected_difficulty:
    st.session_state.q_index = 0
    st.session_state.last_topic = selected_topic
    st.session_state.last_diff = selected_difficulty

# ---------------------------
# MAIN LAYOUT
# ---------------------------
col_left, col_right = st.columns([2, 1])

# ===========================
# LEFT: QUESTION BROWSER
# ===========================
with col_left:
    st.subheader("Question Browser")

    if len(filtered_df) > 0:
        row = filtered_df.iloc[st.session_state.q_index]

        st.markdown(f"### Question {st.session_state.q_index + 1} / {len(filtered_df)}")
        st.markdown(f"**{row['question']}**")

        st.caption(f"Topic: {row['topic']} | Subcategory: {row['subcategory']} | Difficulty: {row['difficulty']}")

        col1, col2, col3 = st.columns([1,2,1])

        with col1:
            if st.button("⬅ Previous", disabled=st.session_state.q_index == 0):
                st.session_state.q_index -= 1

        with col3:
            if st.button("Next ➡", disabled=st.session_state.q_index == len(filtered_df) - 1):
                st.session_state.q_index += 1

        with st.expander(" Show Answer"):
            st.write(row["answer"])

        if pd.notna(row["code_example"]):
            with st.expander(" Show Code Example"):
                st.code(row["code_example"], language="python")

        with st.expander(" Additional Info"):
            st.write("Tags:", row["tags"])
            st.write("Time Complexity:", row["time_complexity"])
            st.write("Space Complexity:", row["space_complexity"])
    else:
        st.warning("No questions found for this filter.")

# ===========================
# RIGHT: CHATBOT
# ===========================
with col_right:
    st.subheader("🤖 Chatbot")

    def is_greeting(text):
        greetings = ["hi", "hello", "salut", "hey", "bonjour"]
        return text.lower().strip() in greetings

    def get_answer(user_input, threshold=0.5):
        query_emb = model.encode(user_input, convert_to_tensor=True)
        cos_scores = util.cos_sim(query_emb, embeddings)[0]

        top_score = cos_scores.max().item()
        top_idx = cos_scores.argmax().item()

        if top_score < threshold:
            return "I am not sure about this question. Please ask a Python-related question."

        return df.iloc[top_idx]["answer"]

    if "chat_history" not in st.session_state:
        st.session_state.chat_history = []

    user_input = st.text_input("Ask me a Python question:")

    if st.button("Send"):
        if user_input.strip() != "":
            if is_greeting(user_input):
                answer = "Hello 👋 Ask me a Python question!"
            else:
                answer = get_answer(user_input)

            st.session_state.chat_history.append((user_input, answer))

    for q, a in st.session_state.chat_history:
        st.markdown(f"**User:** {q}")
        st.markdown(f"**Bot:** {a}")
