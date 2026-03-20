import pytesseract
from PIL import Image
import os
from dotenv import load_dotenv
# from paddleocr import PaddleOCR
load_dotenv()
pytesseract.pytesseract.tesseract_cmd = os.getenv("TESSERACT_PATH")

def extract_text(file):
    image = Image.open(file.file)
    print("open ------------------------", open)
    text = pytesseract.image_to_string(image)
    print("haaaaaa:    ---------------", text)
    return text

def extract_text_from_image(file):
    image = Image.open(file.file)
    return pytesseract.image_to_string(image)

# ocr = PaddleOCR(use_angle_cls=True, lang='en')

# def extract_text1(image_path):
#     result = ocr.ocr(image_path)
#     return result