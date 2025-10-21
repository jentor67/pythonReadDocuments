#!/usr/bin/python3

from PyPDF2 import PdfReader
import glob

Files = glob.glob("Input/*.pdf")

for File in Files:
    print(File)

    reader = PdfReader(File)
    text = ""
    for page in reader.pages:
        text += page.extract_text() or ""
    
    print(text)
    """
    reader = PdfReader(File)
    page = reader.pages[0]

    text = page.extract_text().split("\n")
    for i in range(len(text)):
        if "Count: " in text[i] :
            print(text[i],end="\n\n")
    """

