import streamlit as st
import pandas as pd
from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity

st.title("NaijaSense AI 🇳🇬")
st.write("Context-Aware Nigerian Recommendation Agent")

df = pd.read_csv("data.csv")

model = SentenceTransformer('all-MiniLM-L6-v2')

embeddings = model.encode(df['description'].tolist())

user_input = st.text_input(
    "What are you in the mood for?"
)

if user_input:
    user_embedding = model.encode([user_input])

    similarities = cosine_similarity(
        user_embedding,
        embeddings
    )[0]

    top_indices = similarities.argsort()[-3:][::-1]

    st.subheader("Recommendations")

    for idx in top_indices:
        item = df.iloc[idx]

        st.write(f"### {item['title']}")
        st.write(item['description'])

        st.info(
            f"Recommended because it matches your interest in "
            f"{item['category'].lower()} experiences and aligns "
            f"with your current mood."
        )