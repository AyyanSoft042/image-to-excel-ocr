# Image to Excel OCR (Column-Wise, High Accuracy)

This project converts **tabular images** into **Excel files** with **column-wise exact formatting**.

## Features
- High accuracy OCR using **Tesseract**
- Preprocessing with OpenCV
- Maintains column alignment

## Usage
1. Clone the repo from GitHub
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Add your image in `samples/sample.jpg`
4. Run:
   ```bash
   python src/main.py
   ```

Output will be saved in the `output` folder.
