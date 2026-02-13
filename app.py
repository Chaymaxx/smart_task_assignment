import streamlit as st
import pandas as pd

# ---------------------------
# Charger les données
# ---------------------------
@st.cache_data
def load_data():
    return pd.read_csv("data/python_interview_questions_500.csv")

df = load_data()

st.set_page_config(page_title="Interview Trainer", layout="wide")
st.title("Interview Question Platform")

# ---------------------------
# SIDEBAR FILTERS
# ---------------------------
st.sidebar.header("Filters")

topics = ["All"] + sorted(df["topic"].dropna().unique().tolist())
difficulties = ["All"] + sorted(df["difficulty"].dropna().unique().tolist())

selected_topic = st.sidebar.selectbox("Select Topic", topics)
selected_difficulty = st.sidebar.selectbox("Select Difficulty", difficulties)

# ---------------------------
# Filtrage
# ---------------------------
filtered_df = df.copy()

if selected_topic != "All":
    filtered_df = filtered_df[filtered_df["topic"] == selected_topic]

if selected_difficulty != "All":
    filtered_df = filtered_df[filtered_df["difficulty"] == selected_difficulty]

filtered_df = filtered_df.reset_index(drop=True)

st.sidebar.write(f"Questions disponibles : {len(filtered_df)}")

# ---------------------------
# Initialiser l'index de question
# ---------------------------
if "q_index" not in st.session_state:
    st.session_state.q_index = 0

# Reset index si filtres changent
if st.session_state.get("last_topic") != selected_topic or st.session_state.get("last_diff") != selected_difficulty:
    st.session_state.q_index = 0
    st.session_state.last_topic = selected_topic
    st.session_state.last_diff = selected_difficulty

# ---------------------------
# Affichage question courante
# ---------------------------
if len(filtered_df) > 0:
    row = filtered_df.iloc[st.session_state.q_index]

    st.subheader(f"Question {st.session_state.q_index + 1} / {len(filtered_df)}")
    st.markdown(f"**{row['question']}**")

    st.caption(f"Topic: {row['topic']} | Subcategory: {row['subcategory']} | Difficulty: {row['difficulty']}")

    # Boutons navigation
    col1, col2, col3 = st.columns([1,2,1])

    with col1:
        if st.button(" Previous", disabled=st.session_state.q_index == 0):
            st.session_state.q_index -= 1

    with col3:
        if st.button("Next", disabled=st.session_state.q_index == len(filtered_df) - 1):
            st.session_state.q_index += 1

    # Réponse
    with st.expander("Show Answer"):
        st.write(row["answer"])

    # Code
    if pd.notna(row["code_example"]):
        with st.expander("Show Code Example"):
            st.code(row["code_example"], language="python")

    # Infos
    with st.expander("Additional Info"):
        st.write("Tags:", row["tags"])
        st.write("Time Complexity:", row["time_complexity"])
        st.write("Space Complexity:", row["space_complexity"])

else:
    st.warning("No questions found for this filter.")
