
import requests


def identify_seo_issues(seo_results, keyword_results):

    issues = []

    # 1. Page Title
    if seo_results["title_status"] == "missing":
        issues.append("The page title is missing.")

    elif seo_results["title_status"] == "too short":
        issues.append(
            f"The page title is too short "
            f"({seo_results['title_length']} characters)."
        )

    elif seo_results["title_status"] == "too long":
        issues.append(
            f"The page title is too long "
            f"({seo_results['title_length']} characters)."
        )

    # 2. Meta Description
    if seo_results["description_status"] == "missing":
        issues.append("The meta description is missing.")

    elif seo_results["description_status"] == "too short":
        issues.append("The meta description is too short.")

    elif seo_results["description_status"] == "too long":
        issues.append("The meta description is too long.")

    # 3. H1 Headings
    if seo_results["h1_status"] == "Missing":
        issues.append("The page has no H1 heading.")

    elif seo_results["h1_status"] == "Multiple H1 headings":
        issues.append("The page has multiple H1 headings.")

    # 4. Image ALT Attributes
    if seo_results["missing_alt"] > 0:
        issues.append(
            f"{seo_results['missing_alt']} images "
            "are missing ALT attributes."
        )

    if seo_results["empty_alt"] > 0:
        issues.append(
            f"{seo_results['empty_alt']} images "
            "have empty ALT attributes."
        )

    # 5. Important Keywords
    keywords = keyword_results["important_keywords"]

    if keywords:
        keyword_names = [
            word for word, score in keywords[:5]
        ]

        issues.append(
            "Important keywords identified: "
            + ", ".join(keyword_names)
        )

    return issues


def generate_recommendations(seo_results, keyword_results):

    # Python identifies the verified findings
    issues = identify_seo_issues(
        seo_results,
        keyword_results
    )

    if not issues:
        return (
            "No specific SEO problems were identified "
            "by the analyzer."
        )

    findings = "\n".join(
        f"- {issue}" for issue in issues
    )

    # AI explains the verified findings
    prompt = f"""
    You are an SEO assistant.

    The following findings have already been
    verified by Python:

    {findings}

    Explain these findings in simple language.
    Give practical suggestions for each finding.

    Strict rules:
    1. Do not introduce new SEO problems.
    2. Do not change counts or measurements.
    3. Do not invent keyword frequencies or percentages.
    4. Do not recommend fixing something that is not listed.
    5. Do not invent SEO thresholds or Google ranking claims.
    6. Treat important keywords as informational,
       not as problems.
    """

    response = requests.post(
        "http://localhost:11434/api/generate",
        json={
            "model": "qwen2.5:1.5b",
            "prompt": prompt,
            "stream": False
        },
        timeout=180
    )

    response.raise_for_status()

    result = response.json()

    return result["response"]
