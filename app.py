import streamlit as st
import pandas as pd
from utils.azure_utils import get_sentiment, get_key_phrases
from utils.plots import sentiment_chart, wordcloud_plot

st.set_page_config(page_title="Social Media Insights Dashboard", layout="wide")

st.title("📊 Social Media Insights Dashboard")
st.write("Upload a CSV containing social media comments/posts.")

uploaded_file = st.file_uploader("Upload CSV", type=["csv"])

if uploaded_file:
    df = pd.read_csv(uploaded_file)

    if "comment" not in df.columns:
        st.error("CSV must include a column named 'comment'")
    else:
        st.subheader("📌 Raw Data")
        st.dataframe(df)

        # AI Analysis
        st.subheader("🧠 AI Processing")

        df["sentiment"] = df["comment"].apply(get_sentiment)
        df["key_phrases"] = df["comment"].apply(get_key_phrases)

        st.success("AI analysis completed!")

        st.subheader("🔍 Enhanced Data")
        st.dataframe(df)

        # Visualization
        st.subheader("📊 Sentiment Analysis Visuals")

        sentiment_chart(df)

        st.subheader("☁️ Word Cloud (Key Phrases)")
        all_phrases = [word for phrases in df["key_phrases"] for word in phrases]
        if len(all_phrases) > 0:
            wordcloud_plot(all_phrases)

        # Summary
        st.subheader("📈 Insights Summary")
        st.write(f"Total Comments: {len(df)}")
        st.write(f"Positive: {sum(df['sentiment']=='positive')}")
        st.write(f"Neutral: {sum(df['sentiment']=='neutral')}")
        st.write(f"Negative: {sum(df['sentiment']=='negative')}")
else:
    st.info("Upload a CSV file with a 'comment' column to begin.")