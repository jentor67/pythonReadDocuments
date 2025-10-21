#!/usr/bin/python3

import pdfplumber
import glob

Files = glob.glob("Input/*.pdf")

for File in Files:
    print(File)

    text = ""
    with pdfplumber.open(File) as pdf:
        for page in pdf.pages:
            text += page.extract_text() or ""
    """
    reader = PdfReader(File)
    text = ""
    for page in reader.pages:
        text += page.extract_text() or ""
    """

    print(text)

