import streamlit as st
from azure.ai.textanalytics import TextAnalyticsClient
from azure.core.credentials import AzureKeyCredential

AZURE_ENDPOINT = st.secrets["AZURE_ENDPOINT"]
AZURE_KEY = st.secrets["AZURE_KEY"]

def get_client():
    return TextAnalyticsClient(
        endpoint=AZURE_ENDPOINT,
        credential=AzureKeyCredential(AZURE_KEY)
    )

def get_sentiment(text):
    client = get_client()
    result = client.analyze_sentiment([text])[0]
    return result.sentiment

def get_key_phrases(text):
    client = get_client()
    result = client.extract_key_phrases([text])[0]
    return result.key_phrases