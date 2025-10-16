import requests
from PIL import Image
from io import BytesIO
from config import HF_API_KEY
API_URL = "https://api-inference.huggingface.co/models/stabilityai/stable-diffusion-3-medium-diffusers"
def generate_image_from_text(prompt, str) -> Image.Image:
  headers =  {"Authorization": f"Bearer {HF_API_KEY}"}
  payload = {"inputs": prompt}
  try:
    response = requests.post(API_URL, headers=headers, json=payload, timeout=30)
    response.raise_for_status()
    if "image" in response.headers.get("content type", ""):
      image = Image.open(BytesIO(response.content))
    else:
      raise Exception("The response is not an image. it might be an error message")
  except requests.exceptions.RequestsException as e:
    raise Exception(f"An error occurred while making the request: {e}")
def main():
  """Main loop for user interaction"""
  print("Welcome to the text to image generation app!")
  print("Type exit to quit the app.")
  while True:
    prompt = input("\nEnter a text prompt: ").strip()
    if prompt.lower() == "exit":
      break
    print("GEnerating image...")
    try:
      image = generate_image_from_text(prompt)
      image.show()
      save_option = input("Do you want to save the image? (yes/no): ").strip().lower()
      if save_option == "yes":
        filename = input("Enter the filename (without extension): ").strip()
        file_name = "".join(c for c in prompt if c.isalnum() or c in ('_', '-')).rstrip()
        image.save(f"{file_name}.png\n")
        print(f"Image saved as {file_name}.png")
    except Exception as e:
       print(f"An error occurred: {e}")
    print("-" * 80 + "\n")
if __name__ == "__main__":
   main()