from app.services.pdf_reader import extract_text_from_pdf

pdf_path = "documents/ijebu_ode_property.pdf"

text = extract_text_from_pdf(pdf_path)

print(text[:1000])  # print first 1000 characters
