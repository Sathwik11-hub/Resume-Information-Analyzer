import json

import streamlit as st

from extractor import extract_resume_data
from utils import extract_text_from_uploaded_file

st.set_page_config(
    page_title="Resume Information Extractor",
    page_icon="📄",
    layout="centered",
)


def render_header() -> None:
    st.title("Resume Information Extractor")
    st.caption("Rule-based extraction: Name, Email, Phone, Skills, Experience")


def render_extraction_result(resume_text: str, source_label: str) -> dict:
    extracted = extract_resume_data(resume_text)

    st.subheader("Structured JSON Output")
    st.json(extracted)
    json_payload = json.dumps(extracted, indent=2)
    st.download_button(
        label=f"Download JSON ({source_label})",
        data=json_payload,
        file_name=f"resume_data_{source_label}.json",
        mime="application/json",
    )

    return extracted


def home_page() -> None:
    st.write("Upload a resume file or paste resume text to extract structured JSON.")

    st.subheader("Quick Output Schema")
    st.code(
        json.dumps(
            {
                "name": "string",
                "email": "string",
                "phone": "string",
                "skills": ["string"],
                "total_experience_years": "number | not_available",
            },
            indent=2,
        ),
        language="json",
    )


def upload_page() -> None:
    st.subheader("Upload Resume")
    uploaded_file = st.file_uploader(
        "Upload resume file",
        type=["pdf", "docx", "txt"],
        accept_multiple_files=False,
    )

    if not uploaded_file:
        st.info("Upload a file to start extraction.")
        return

    extracted_text = extract_text_from_uploaded_file(uploaded_file)
    if not extracted_text:
        st.error("Could not extract readable text from this file.")
        return

    if st.button("Extract from Uploaded File"):
        render_extraction_result(extracted_text, uploaded_file.name.replace(".", "_"))


def paste_text_page() -> None:
    st.subheader("Paste Resume Text")
    resume_text = st.text_area(
        "Paste resume text here",
        height=320,
        placeholder="Paste candidate resume content...",
    )

    if st.button("Extract from Pasted Text"):
        if not resume_text.strip():
            st.warning("Please paste resume text before extracting.")
            return

        render_extraction_result(resume_text, "pasted_text")


def about_page() -> None:
    st.subheader("About Project")
    st.write("This project uses regex and parsing rules to extract information.")
    st.write("No hallucination: missing values are returned as 'not_available'.")
    st.write("Skills default to an empty list when not found.")

    st.markdown("**Supported fields:**")
    st.write("- Name")
    st.write("- Email")
    st.write("- Phone")
    st.write("- Skills")
    st.write("- Total experience years")

    st.markdown("**Missing-data behavior:**")
    st.write("- Name/Email/Phone/Experience: not_available")
    st.write("- Skills: []")


def main() -> None:
    render_header()

    st.sidebar.title("Navigation")
    page = st.sidebar.radio(
        "Go to",
        ["Home", "Upload Resume", "Paste Text", "About Project"],
    )

    if page == "Home":
        home_page()
    elif page == "Upload Resume":
        upload_page()
    elif page == "Paste Text":
        paste_text_page()
    else:
        about_page()


if __name__ == "__main__":
    main()
