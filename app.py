import json
import streamlit as st

from doc_reader import read_document
from intelligence import analyze_document

st.set_page_config(page_title="Document Intelligence", page_icon="📄")
st.title("📄 Document Intelligence")
st.write("Upload a PDF or TXT file to get a summary and key details.")

uploaded = st.file_uploader("Choose a document", type=["pdf", "txt"])


def show_list(title, items):
    st.subheader(title)
    if items:
        for item in items:
            st.write("•", item)
    else:
        st.caption("Nothing found in this document.")


if uploaded is not None:
    try:
        text = read_document(uploaded.name, uploaded.getvalue())
    except ValueError as error:
        st.error(str(error))
        st.stop()

    st.success(f"Read {len(text):,} characters from {uploaded.name}")

    with st.expander("Show extracted text"):
        st.text(text[:5000])

    if st.button("Analyze document"):
        with st.spinner("Gemini is reading your document..."):
            try:
                result = analyze_document(text)
            except Exception as error:
                st.error(f"Could not analyze the document: {error}")
                st.stop()

        st.header(result.get("document_type", "Document"))

        st.subheader("Summary")
        st.write(result.get("summary", ""))

        show_list("Key points", result.get("key_points", []))

        col1, col2 = st.columns(2)
        with col1:
            show_list("People", result.get("people", []))
            show_list("Dates", result.get("dates", []))
        with col2:
            show_list("Organizations", result.get("organizations", []))
            show_list("Amounts", result.get("amounts", []))

        show_list("Action items", result.get("action_items", []))

        st.download_button(
            "Download results (JSON)",
                       data=json.dumps(result, indent=2, ensure_ascii=False),
            file_name="analysis.json",
        )