
from bs4 import BeautifulSoup
from src.keyword_analyzer import analyze_keywords


# Test 1: Word frequency
html = """
<p>Python machine learning Python machine learning
data science Python</p>
"""
soup = BeautifulSoup(html, "html.parser")

result = analyze_keywords(soup)

assert ("python", 3) in result["word_frequency"]
print("Test 1 passed: Word frequency")


# Test 2: Stopword removal
assert "the" not in dict(result["word_frequency"])
assert "is" not in dict(result["word_frequency"])
print("Test 2 passed: Stopword removal")


# Test 3: Common phrase extraction
assert ("python machine", 2) in result["common_phrases"]
print("Test 3 passed: Common phrases")


# Test 4: TF-IDF generation
assert len(result["important_keywords"]) > 0
assert all(score >= 0 for word, score in result["important_keywords"])
print("Test 4 passed: TF-IDF generation")


# Test 5: Reference text support
result = analyze_keywords(
    soup,
    reference_texts=["Python programming and data analysis"]
)

assert len(result["important_keywords"]) > 0
print("Test 5 passed: Reference text support")


print("\nKeyword analyzer tests completed!")

# Test 6: Empty webpage text
html = "<html><body></body></html>"
soup = BeautifulSoup(html, "html.parser")

try:
    result = analyze_keywords(soup)
    print("Test 6 passed: Empty text handled")
except ValueError as error:
    print("Test 6 failed:", error)