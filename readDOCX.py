#!/usr/bin/python3
from docx import Document
import glob

Files = glob.glob("Input/*.docx")

for File in Files:
    print(File)

    # Load the Word document
    doc = Document(File)

    
    # Extract all text
    full_text = []
    for para in doc.paragraphs:
        full_text.append(para.text)
    
    # Join all paragraphs into one string
    text = "\n".join(full_text)
    
    print(text)
