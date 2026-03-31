import pdfplumber
import pytesseract
from PIL import Image
import os

async def extract_data(files):
    extracted_text = ""
    images = []

    for file in files:
        content = await file.read()
        filename = file.filename

        if filename.endswith(".pdf"):
            with open("temp.pdf", "wb") as f:
                f.write(content)

            with pdfplumber.open("temp.pdf") as pdf:
                for page in pdf.pages:
                    extracted_text += page.extract_text() or ""

        elif filename.endswith((".png", ".jpg", ".jpeg")):
            with open("temp.png", "wb") as f:
                f.write(content)

            text = pytesseract.image_to_string(Image.open("temp.png"))
            extracted_text += text
            images.append("temp.png")

    return {
        "text": extracted_text,
        "images": images
    }