import requests
import time
from reportlab.pdfgen import canvas

# Create dummy PDF
pdf_file = "test_doc.pdf"
c = canvas.Canvas(pdf_file)
c.drawString(100, 750, "Hello World")
c.drawString(100, 700, "This is a test document.")
c.save()

print("Sending request to /extract...")
try:
    with open(pdf_file, 'rb') as f:
        start = time.time()
        response = requests.post('http://localhost:8000/extract', files={'file': f})
        print(f"Response status: {response.status_code}")
        print(f"Response text: {response.text[:200]}...")
        print(f"Time taken: {time.time() - start:.2f}s")
except Exception as e:
    print(f"Request failed: {e}")
