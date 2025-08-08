import requests
from bs4 import BeautifulSoup

url = 'https://www.aljazeera.com/'
headers = {
    'User-Agent': 'Mozilla/5.0'
}

response = requests.get(url, headers=headers)
response.raise_for_status()  

soup = BeautifulSoup(response.content, 'html.parser')

headline_tags = soup.find_all('h3', class_='gc__title')

with open('headlines.txt', 'w', encoding='utf-8') as file:
    for idx, tag in enumerate(headline_tags):
        headline = tag.get_text(strip=True)
        if headline:
            file.write(f"{idx+1}. {headline}\n")

print("✅ Headlines scraped and saved to headlines.txt")
