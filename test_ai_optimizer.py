
from src.ai_optimizer import (
    generate_recommendations,
    identify_seo_issues
)


seo_results = {
    "title": "Python Programming",
    "title_length": 18,
    "title_status": "too short",
    "meta_description": "Learn Python programming with practical examples and tutorials.",
    "description_length": 62,
    "description_status": "very noice",
    "h1_count": 1,
    "h1_headings": ["Python Programming"],
    "h1_status": "Very Noice",
    "total_images": 5,
    "missing_alt": 0,
    "empty_alt": 2,
    "internal_links": 4,
    "external_links": 20
}

keyword_results = {
    "total_words": 100,
    "unique_words": 40,
    "word_frequency": [
        ("python", 10),
        ("programming", 8),
        ("coding", 5)
    ],
    "common_phrases": [
        ("python programming", 5)
    ],
    "important_keywords": [
        ("python", 0.45),
        ("programming", 0.35),
        ("coding", 0.20)
    ]
}


# Test 1: Python verified findings
print("--- Verified Python Findings ---")

issues = identify_seo_issues(
    seo_results,
    keyword_results
)

for issue in issues:
    print("-", issue)


# Test 2: AI recommendations
print("\n--- AI Recommendations ---")

recommendations = generate_recommendations(
    seo_results,
    keyword_results
)

print(recommendations)

print("\nAI optimizer test completed!")
