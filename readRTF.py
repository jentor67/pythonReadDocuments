#!/usr/bin/python3
from striprtf.striprtf import rtf_to_text
import glob

Files = glob.glob("Input/*.rtf")

for File in Files:
    print(File)

    # Read and convert RTF file
    with open(File, "r", encoding="utf-8") as file:
        rtf_content = file.read()
    
    plain_text = rtf_to_text(rtf_content)
    print(plain_text)



