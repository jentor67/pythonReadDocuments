#!/usr/bin/python3
import subprocess
import glob

Files = glob.glob("Input/*.doc")

for File in Files:
    print(File)

    text = subprocess.check_output(['catdoc', File])
    print(text.decode('utf-8'))


