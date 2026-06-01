from pdf2image import convert_from_path 
old_pdf = convert_from_path("Assignment_10216_Content_Document_20260427033440850PM.pdf",poppler_path=r" C:\python project\poppler-26.02.0\Library\bin")
for i, page in enumerate(old_pdf):
    page.save(f"page_{i}.jpg", "JPEG")
    

