import PyPDF2

def remove_pages(input_pdf_path: str, output_pdf_path: str, pages_to_remove: list[int]):

    reader = PyPDF2.PdfReader(input_pdf_path)
    writer = PyPDF2.PdfWriter()
    total_pages = len(reader.pages)

    # Convert to 0-based indexes
    pages_to_remove = [p - 1 for p in pages_to_remove if 1 <= p <= total_pages]

    for i in range(total_pages):
        if i not in pages_to_remove:
            writer.add_page(reader.pages[i])

    with open(output_pdf_path, "wb") as out_file:
        writer.write(out_file)

    return output_pdf_path
