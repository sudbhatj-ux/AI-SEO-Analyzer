
from bs4 import BeautifulSoup
from src.seo_anlyzer import analyze_seo


# Test 1: Missing title
html = "<html><body><h1>Welcome</h1></body></html>"
soup = BeautifulSoup(html, "html.parser")
result = analyze_seo(soup, "https://example.com")

assert result["title_status"] == "missing"
print("Test 1 passed: Missing title")


# Test 2: Missing meta description
assert result["description_status"] == "missing"
print("Test 2 passed: Missing description")


# Test 3: Missing H1
html = "<html><head><title>Example Website</title></head><body></body></html>"
soup = BeautifulSoup(html, "html.parser")
result = analyze_seo(soup, "https://example.com")

assert result["h1_status"] == "Missing"
print("Test 3 passed: Missing H1")


# Test 4 and 5: Missing and empty ALT attributes
html = """
<html>
<body>
    <img src="image1.jpg">
    <img src="image2.jpg" alt="">
    <img src="image3.jpg" alt="Example image">
</body>
</html>
"""

soup = BeautifulSoup(html, "html.parser")
result = analyze_seo(soup, "https://example.com")

assert result["total_images"] == 3
assert result["missing_alt"] == 1
assert result["empty_alt"] == 1

print("Test 4 passed: Missing ALT attribute")
print("Test 5 passed: Empty ALT attribute")

print("\nAll SEO analyzer tests passed!")
