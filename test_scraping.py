import requests
from bs4 import BeautifulSoup

WEBSITE_URL = "https://botpenguin.com/"

def test_scrape():
    print(f"Testing scrape for {WEBSITE_URL}...")
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
    }
    response = requests.get(WEBSITE_URL, headers=headers, timeout=10)
    print(f"Status Code: {response.status_code}")
    
    soup = BeautifulSoup(response.text, 'html.parser')
    for s in soup(["script", "style", "nav", "footer", "header"]):
        s.decompose()

    tags = soup.find_all(['h1', 'h2', 'h3', 'p', 'li'])
    print(f"Found {len(tags)} relevant text blocks.")
    
    for i, tag in enumerate(tags[:10]):
        print(f"{i+1}: {tag.get_text(strip=True)[:100]}...")

if __name__ == "__main__":
    test_scrape()
