#!/usr/bin/python3

from docx import Document

doc = Document()
doc.add_heading('Hello World', 0)
doc.add_paragraph('This is a test document.')
doc.save('example.docx')

