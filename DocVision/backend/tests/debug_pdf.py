import fitz
import json

doc = fitz.open("temp_M_Resume.pdf")
page = doc[0]
page_dict = page.get_text("dict")

output = []
for b in page_dict["blocks"]:
    if b["type"] == 0:
        for line in b["lines"]:
            text = "".join([s["text"] for s in line["spans"]])
            output.append({
                "bbox": line["bbox"],
                "text": text
            })

with open("debug_pdf_dict.json", "w", encoding="utf-8") as f:
    json.dump(output, f, indent=2)

print("Dumped early info to debug_pdf_dict.json")
