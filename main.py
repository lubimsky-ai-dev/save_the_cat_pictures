import requests
import json

with open("Token.md", "r") as file:
    ya_token = file.read().strip()

def download_picture():
    text = input("Введите текст для картинки - ")

    url_cat= "https://cataas.com/cat/says/"

    response = requests.get(f"{url_cat}{text}")

    with open(f"{text}.jpg", "wb") as picture:
        picture.write(response.content)

    data = {
    "filename": f"{text}.jpg",
    "size": len(response.content)
}
    with open("info.json", "w", encoding="utf-8") as file:
        json.dump(data, file, indent=4, ensure_ascii=False)
    return text

    
def save_picture(ya_token,text):
    folder_name = "AIE-TRF-10"
    url = "https://cloud-api.yandex.net/v1/disk/resources"

    headers = {
    "Authorization": f"OAuth {ya_token}"
    }

    params = {
    "path": folder_name
    }

    response = requests.get(url, headers=headers, params=params)

    if response.status_code == 404:
        response = requests.put(url, headers=headers, params=params)
        response.raise_for_status()
        print("Папка создана")

    elif response.status_code == 200:
        print("Папка уже существует")

    else:
        response.raise_for_status()
    url = "https://cloud-api.yandex.net/v1/disk/resources/upload"
    
    params = {
    "path": f"{folder_name}/{text}.jpg",
    "overwrite": "true"
    }

    response = requests.get(url, headers=headers, params=params)
    response.raise_for_status()

    upload_url = response.json()["href"]
    
    with open(f"{text}.jpg", "rb") as file:
        response = requests.put(upload_url, data=file)

    response.raise_for_status()

    print("Файл отправлен на Яндекс Диск")

text = download_picture()
save_picture(ya_token, text)

