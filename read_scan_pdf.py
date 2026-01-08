from pdf2image import convert_from_path
import pytesseract
import os
import sys

# Fix UTF-8 terminal
sys.stdout.reconfigure(encoding="utf-8")

# Path tesseract
pytesseract.pytesseract.tesseract_cmd = (
    r"C:\\Program Files\\Tesseract-OCR\\tesseract.exe"
)

pdf_path = "scan_pdf.pdf"

poppler_path = os.path.join(os.getcwd(), "poppler-25.12.0", "Library", "bin")

# OCR config chuẩn cho văn bản sách
custom_config = r"--oem 3 --psm 6"

pages = convert_from_path(pdf_path, dpi=300, poppler_path=poppler_path)

full_text = ""

for i, page in enumerate(pages):
    text = pytesseract.image_to_string(page, lang="vie", config=custom_config)
    full_text += f"\n--- Trang {i+1} ---\n{text}"

with open("output.txt", "w", encoding="utf-8") as f:
    f.write(full_text)

print("OCR xong (khong tien xu ly anh)")
