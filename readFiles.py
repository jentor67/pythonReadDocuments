#!/usr/bin/python3
import glob
import os
import modules

docxClass = modules.docxText()
docClass = modules.docText()
rtfClass = modules.rtfText()
pdfClass = modules.pdfText()

# Word 2007 extension
word2007 = (".docx", ".DOCX")
# Word 1983 extension
word1983 = (".doc", ".DOC")
# rtf extension
rtfFiles = (".rtf", ".RTF")
# PDF extension
pdfFiles = (".pdf", ".PDF")

directory_path = "Input"

extensions = word2007 + word1983 + rtfFiles + pdfFiles 

Files = sum(
        [glob.glob(os.path.join(directory_path, "*" + x)) 
         for x in extensions], 
        [])

for File in Files:

    if any(sub in File for sub in word2007):
        text = docxClass.read_text(File)
    elif any(sub in File for sub in word1983):
        text = docClass.read_text(File)
    elif any(sub in File for sub in rtfFiles):
        text = rtfClass.read_text(File)
    elif any(sub in File for sub in pdfFiles):
        text = pdfClass.read_text(File)
    else:
        print("NO")

    print("---",File,"---",text)

    
