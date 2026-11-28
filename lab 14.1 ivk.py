import os
import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin, urlparse
site_url = "https://www.python.org/"
folder = "downloaded_images"
os.makedirs(folder, exist_ok=True)
response = requests.get(site_url)
response.raise_for_status()
soup = BeautifulSoup(response.text, "html.parser")
images = soup.find_all("img")
print(f"Знайдено зображень: {len(images)}")
for i, img in enumerate(images, start=1):
    image_url = img.get("src")
    if not image_url:
        continue
    image_url = urljoin(site_url, image_url)
    try:
        image_response = requests.get(image_url, timeout=15)
        image_response.raise_for_status()
        extension = os.path.splitext(
            urlparse(image_url).path
        )[1]
        if not extension:
            extension = ".jpg"
        filename = f"image_{i}{extension}"
        filepath = os.path.join(folder, filename)
        with open(filepath, "wb") as file:
            file.write(image_response.content)
        print(f"Завантажено: {filename}")
    except requests.RequestException as error:
        print(f"Помилка завантаження {image_url}: {error}")
print("Завантаження завершено!")