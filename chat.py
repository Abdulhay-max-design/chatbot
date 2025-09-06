# app.py
# -*- coding: utf-8 -*-
import streamlit as st
import pandas as pd
import random

st.set_page_config(page_title="Custom Vocabulary Chatbot", layout="wide")

st.title("🌍 Language Learning Chatbot with Custom Vocabulary")
st.write("Upload your own CSV file with vocabulary and practice interactively!")

# -----------------------------
# تحميل ملف الكلمات
# -----------------------------
uploaded_file = st.file_uploader("📂 Upload your vocabulary CSV", type=["csv"])

if uploaded_file:
    vocab_df = pd.read_csv(uploaded_file)
    # التأكد أن الأعمدة موجودة
    required_cols = {"language", "word", "translation"}
    if not required_cols.issubset(vocab_df.columns):
        st.error("❌ CSV file must have columns: language, word, translation")
        st.stop()
else:
    st.info("ℹ️ Please upload a CSV file to start (columns: language, word, translation).")
    st.stop()

# -----------------------------
# اختيار اللغة
# -----------------------------
languages = vocab_df["language"].unique().tolist()
target_lang = st.selectbox("Choose target language:", languages)

# -----------------------------
# حفظ المحادثة
# -----------------------------
if "chat" not in st.session_state:
    st.session_state.chat = []

user_input = st.text_input("💬 Enter your message:")

if st.button("Send") and user_input:
    # اختيار كلمة عشوائية من اللغة المختارة
    subset = vocab_df[vocab_df["language"] == target_lang]
    if subset.empty:
        response = f"No words found for {target_lang}. Please update your CSV file."
    else:
        row = subset.sample(1).iloc[0]
        word, translation = row["word"], row["translation"]

        # توليد الرد
        response = f"""
**Vocabulary:** {word} ({translation})  
**Example Sentence:** {word} ...  

**Practice:**  
1. Translate this: "{translation}" → {target_lang}  
2. Fill in the blank: "{word[0]}____"  
        """

    st.session_state.chat.append(("You", user_input))
    st.session_state.chat.append(("Bot", response))

# -----------------------------
# عرض المحادثة
# -----------------------------
for role, msg in st.session_state.chat:
    if role == "You":
        st.markdown(f"**👤 You:** {msg}")
    else:
        st.markdown(f"**🤖 Bot:** {msg}")
