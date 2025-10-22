#!/usr/bin/python3
from docx import Document
from striprtf.striprtf import rtf_to_text
import subprocess
import fitz # PyMuPDF

class docxText:

    def read_text(self,File):

        # Load the Word document
        doc = Document(File)
    
        # Extract all text
        full_text = []
        for para in doc.paragraphs:
            full_text.append(para.text)
    
        # Join all paragraphs into one string
        text = "\n".join(full_text)
   
        return text


class docText:

    def read_text(self,File):
        text = subprocess.check_output(['catdoc', File])
    
        return text

   
class pdfText:

    def read_text(self,File):
        # Open the PDF file
        pdf_path = File
        pdf = fitz.open(pdf_path)

        # Extract text from each page
        text = ""
        for page in pdf:
            text += page.get_text()

        pdf.close()

        return text


class rtfText:

    def read_text(self,File):
        # Read and convert RTF file
        with open(File, "r", encoding="utf-8") as file:
            rtf_content = file.read()
    
        text = rtf_to_text(rtf_content)
        
        return text


   
