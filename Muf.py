#!/usr/bin/python3

import fitz  # PyMuPDF
import glob

Files = glob.glob("Input/*.pdf")

for File in Files:
    print(File)

    # Open the PDF file
    pdf_path = File
    pdf = fitz.open(pdf_path)
    
    # Extract text from each page
    text = ""
    for page in pdf:
        text += page.get_text()
    
    pdf.close()
    
    print(text)

