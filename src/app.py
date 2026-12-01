import streamlit as st
from rag import answer

st.set_page_config(page_title="مساعد قانون العمل", page_icon="⚖️")

st.markdown(
    """
<style>
@import url('https://fonts.googleapis.com/css2?family=Cairo:wght@400;700&display=swap');
html, body, .stApp, .stMarkdown, textarea, input, button {
    font-family: 'Cairo', sans-serif;
    direction: rtl;
    text-align: right;
}
</style>
""",
    unsafe_allow_html=True,
)

if "history" not in st.session_state:
    st.session_state.history = []

st.title("⚖️ مساعد نظام العمل السعودي")

with st.form("ask_form", clear_on_submit=True):
    question = st.text_area("اكتب سؤالك:", height=100)
    submitted = st.form_submit_button("اسأل")

if submitted and question.strip():
    with st.spinner("جاري البحث في النظام..."):
        text, headings = answer(question.strip())
    st.session_state.history.insert(
        0, {"q": question.strip(), "a": text, "src": headings}
    )

for i, item in enumerate(st.session_state.history):
    st.markdown("---")
    st.markdown("*السؤال:* " + item["q"])
    st.markdown(item["a"])
    if item["src"]:
        with st.expander("المصادر (المواد المستخدمة)", expanded=(i == 0)):
            for h in item["src"]:
                st.markdown("- " + str(h))