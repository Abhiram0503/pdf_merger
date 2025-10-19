import PyPDF2
import os

def merge_pdfs(input_folder: str, output_path: str):
    merger = PyPDF2.PdfMerger()
    for file in sorted(os.listdir(input_folder)):
        if file.endswith(".pdf"):
            merger.append(os.path.join(input_folder, file))
    merger.write(output_path)
    merger.close()
    return output_path
