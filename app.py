import streamlit as st
import os
from merge import merge_pdfs
from remove_pages import remove_pages

UPLOAD_DIR = "uploads"
os.makedirs(UPLOAD_DIR, exist_ok=True)

st.set_page_config(page_title="PDF Tool", page_icon="📄", layout="centered")

st.title("📄 PDF Toolkit")
st.subheader("Merge PDFs or Remove Pages Easily")

# --- Tabs ---
tab1, tab2 = st.tabs(["📚 Merge PDFs", "🧹 Remove Pages"])

# -------------------- TAB 1: MERGE --------------------
with tab1:
    st.header("Merge PDFs")
    uploaded_files = st.file_uploader("Upload PDF files to merge", accept_multiple_files=True, type="pdf")

    if uploaded_files and st.button("Merge PDFs"):
        for f in uploaded_files:
            with open(os.path.join(UPLOAD_DIR, f.name), "wb") as out:
                out.write(f.read())

        output_path = os.path.join(UPLOAD_DIR, "merged_output.pdf")
        merge_pdfs(UPLOAD_DIR, output_path)

        st.success("✅ PDFs merged successfully!")
        with open(output_path, "rb") as f:
            st.download_button("📥 Download merged PDF", f, file_name="merged_output.pdf")

# -------------------- TAB 2: REMOVE PAGES --------------------
with tab2:
    st.header("Remove Pages from a PDF")
    uploaded_pdf = st.file_uploader("Upload a PDF to clean up", type="pdf", key="remove_pdf")

    if uploaded_pdf:
        pages_to_remove = st.text_input("Enter page numbers to remove (comma-separated): e.g., 1,3,5")
        if st.button("Remove Selected Pages"):
            input_path = os.path.join(UPLOAD_DIR, uploaded_pdf.name)
            with open(input_path, "wb") as out:
                out.write(uploaded_pdf.read())

            output_path = os.path.join(UPLOAD_DIR, "cleaned_output.pdf")

            try:
                pages = [int(p.strip()) for p in pages_to_remove.split(",") if p.strip().isdigit()]
                remove_pages(input_path, output_path, pages)

                st.success(f"✅ Removed pages: {pages}")
                with open(output_path, "rb") as f:
                    st.download_button("📥 Download cleaned PDF", f, file_name="cleaned_output.pdf")
            except Exception as e:
                st.error(f"Error: {e}")
