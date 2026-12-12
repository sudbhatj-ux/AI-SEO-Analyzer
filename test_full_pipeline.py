print("TEST FILE IS RUNNING")

from src.crawler import fetch_page
from src.seo_anlyzer import analyze_seo
from src.keyword_analyzer import analyze_keywords
from src.ai_optimizer import generate_recommendations

url = "https://example.com"

print("\nStarting SEO Analysis...\n")

# 1. Crawl the website
page = fetch_page(url)
print("Website fetched successfully!")

# 2.Performance SEO analysis
seo_results = analyze_seo(page["soup"], url)
print("\nSEO ANALYSIS:")
for key, value in seo_results.items():
    print(f"{key}:{value}")

# 3.Performance keyword analysis
keyword_results = analyze_keywords(page["soup"])
print("\nKEYWORD ANALYSIS:")
for key, value in keyword_results.items():
    print(f"{key}:{value}")

# 4.Generate AI recommendations
recommendations = generate_recommendations(seo_results, keyword_results)
print("\nAI-GENERATED RECCOMMENDATIONS:")
print(recommendations)
print("\nFull SEO Pipeline Completed!")
