
from database.db_manager import (
    create_tables,
    save_analysis,
    get_analysis_history,
    get_analysis_details
)


# Create database tables
create_tables()


# Sample test data
seo_results = {
    "title": "Test Website",
    "title_length": 13,
    "title_status": "too short",
    "missing_alt": 0,
    "empty_alt": 2
}

keyword_results = {
    "total_words": 100,
    "unique_words": 40,
    "word_frequency": [("python", 10)],
    "common_phrases": [("python programming", 5)],
    "important_keywords": [("python", 0.45)]
}

recommendations = "Improve the page title and review empty ALT attributes."


# Test 1: Save first analysis
id1 = save_analysis(
    "https://example1.com",
    seo_results,
    keyword_results,
    recommendations
)

assert id1 is not None
print("Test 1 passed: First analysis saved")


# Test 2: Save second analysis
id2 = save_analysis(
    "https://example2.com",
    seo_results,
    keyword_results,
    recommendations
)

assert id2 is not None and id2 != id1
print("Test 2 passed: Multiple analyses saved")


# Test 3: Retrieve analysis history
history = get_analysis_history()

assert any(item[0] == id1 for item in history)
assert any(item[0] == id2 for item in history)

print("Test 3 passed: Analysis history retrieved")


# Test 4: Retrieve correct analysis details
details = get_analysis_details(id1)

assert details is not None
assert details["seo_results"]["title"] == "Test Website"
assert details["keyword_results"]["total_words"] == 100
assert details["recommendations"] == recommendations

print("Test 4 passed: Analysis details retrieved")


# Test 5: Invalid analysis ID
invalid_details = get_analysis_details(-999)

assert invalid_details is None

print("Test 5 passed: Invalid ID handled")


print("\nAll database tests passed!")
