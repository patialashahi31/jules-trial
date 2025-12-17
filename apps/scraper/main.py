import requests
from bs4 import BeautifulSoup

def scrape_example():
    url = "https://example.com"
    try:
        response = requests.get(url)
        response.raise_for_status()

        soup = BeautifulSoup(response.text, 'html.parser')

        title = soup.title.string
        print(f"Page Title: {title}")

        paragraphs = soup.find_all('p')
        for i, p in enumerate(paragraphs):
            print(f"Paragraph {i+1}: {p.get_text()}")

    except requests.exceptions.RequestException as e:
        print(f"Error fetching {url}: {e}")

if __name__ == "__main__":
    scrape_example()
