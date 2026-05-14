import requests

url = "http://localhost:8000/extract"
files = {'file': open(r'C:\Users\vyshn\.gemini\antigravity\brain\5d8bf1b7-99ab-48be-99d9-ba9c0d4aa7f5\uploaded_image_1768890141284.png', 'rb')} 
# Note: I need to make sure this file exists, created from the user's uploaded artifact if possible.
# Since I cannot easily access the artifact file from here without its path, 
# I will create a dummy image for testing first if the real one isn't available.

try:
    response = requests.post(url, files=files)
    print(response.json())
except Exception as e:
    print(f"Error: {e}")
