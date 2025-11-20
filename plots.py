import matplotlib.pyplot as plt
from wordcloud import WordCloud
import pandas as pd
import streamlit as st

def sentiment_chart(df):
    fig, ax = plt.subplots()
    df["sentiment"].value_counts().plot(kind="bar", ax=ax)
    ax.set_title("Sentiment Distribution")
    st.pyplot(fig)

def wordcloud_plot(text_list):
    text = " ".join(text_list)
    wc = WordCloud(width=800, height=400).generate(text)
    fig, ax = plt.subplots(figsize=(10, 5))
    ax.imshow(wc, interpolation='bilinear')
    ax.axis("off")
    st.pyplot(fig)