from src.crawler import fetch_page
from src.seo_anlyzer import analyze_seo

url = "https://example.com"

# Fetch website
page = fetch_page(url)

# Analyze SEO
results = analyze_seo(page["soup"], url)

# Display results
for key, value in results.items():
    print(f"{key}: {value}")