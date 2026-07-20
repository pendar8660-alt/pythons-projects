from docx import Document
import re

doc = Document("16326594279577918.docx")

text = ""

for para in doc.paragraphs :
    text += para.text + " "

numbers = re.findall(r'\d+(?:\.\d+)?' , text)

total = 0 

for num in numbers :
    total += float(num)

print(f"sum of numbers : {total}")
