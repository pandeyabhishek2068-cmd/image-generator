import requests
from PIL import Image
from io import BytesIO
from config import AP_API_KEY as key

URL = "https://api-inference.huggingface.co/models/stabilityai/stable-diffusion-3-medium-diffusers"

def generate_image(prompt):
    headers = {
        "Authorization": f"Bearer {key}",
        "Accept": "image/png"
    }
    payload = {
        "inputs": prompt
    }

    try:
        response = requests.post(URL, headers=headers, json=payload, timeout=60)
        response.raise_for_status()  # Raise error if request fails

        if "image" in response.headers.get("Content-Type", ""):
            img = Image.open(BytesIO(response.content))
            img.show()
            return img
        else:
            print("Error: Response did not return an image.")
            print(response.text)
    except requests.exceptions.RequestException as e:
        print(f"Request failed: {e}")

while True:
    prompt = input("What do you want to generate? ").strip()
    if not prompt:
        print("Please enter something.")
        continue

    generate_image(prompt)

    choice = input("Press 0 to continue, anything else to stop: ")
    if choice != "0":
        break
