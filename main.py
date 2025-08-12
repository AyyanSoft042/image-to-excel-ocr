import cv2
import pytesseract
import pandas as pd
import numpy as np
import os

# Config
INPUT_IMAGE = "samples/sample.jpg"
OUTPUT_EXCEL = "output/result.xlsx"

def preprocess_image(image_path):
    img = cv2.imread(image_path)
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    gray = cv2.threshold(gray, 150, 255, cv2.THRESH_BINARY_INV | cv2.THRESH_OTSU)[1]
    return gray

def extract_table(image_path):
    img = preprocess_image(image_path)
    custom_config = r'--oem 3 --psm 6'
    data = pytesseract.image_to_data(img, config=custom_config, output_type=pytesseract.Output.DATAFRAME)
    data = data.dropna(subset=['text'])
    return data

def export_to_excel(data, output_path):
    df = pd.DataFrame(data['text'])
    df.to_excel(output_path, index=False, header=False)
    print(f"Saved to {output_path}")

if __name__ == "__main__":
    if not os.path.exists(INPUT_IMAGE):
        print("Sample image not found in samples/ folder")
    else:
        data = extract_table(INPUT_IMAGE)
        export_to_excel(data, OUTPUT_EXCEL)
