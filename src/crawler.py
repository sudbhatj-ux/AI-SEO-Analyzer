import requests
from bs4 import BeautifulSoup
from urllib.parse import urlparse

def fetch_page(url):
    parsed_url = urlparse(url)

    if parsed_url.scheme not in['http','https'] or not parsed_url.netloc:
        raise ValueError("Invalid website URL")
    headers ={
        "User-Agent": "Mozilla/5.0 (compatible;SEOAnalyzer)" 
    }
    try:
        response = requests.get(
            url,
            headers = headers,
            timeout = 15
        )
        response.raise_for_status()

        html_content = response.text



        soup = BeautifulSoup(html_content,"html.parser")


        return {
            "url": url,
            "status_code": response.status_code,
            "html " : html_content,
            "soup": soup
        }
    except requests.exceptions.RequestException as error:
        raise ConnectionError(f"website fetching failed: {error}")








