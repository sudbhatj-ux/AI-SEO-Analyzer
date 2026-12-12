from bs4 import BeautifulSoup

from urllib.parse import urlparse, urljoin

def analyze_seo(soup,page_url):

    results ={}


    #1.Page Title:
    title = soup.title.string.strip() if soup.title and soup.title.string else "" 
    results["title"] = title
    results["title_length"] = len(title)

    results["title_status"] = (
        "missing" if not title
        else "too short" if len(title)<30
        else "too long" if len(title)>70
        else "noice"
    )


    meta_description = soup.find("meta", attrs={"name":"description"})

    description = ( 
        meta_description.get("content","").strip()
        if meta_description else ""
    )



    results["meta_description"] = description;
    results["description_length"] = len(description);
    results["description_status"] = (
        "missing" if not description
        else "too long" if len(description) > 160
        else "too short" if len(description)<50
        else "very noice"

    )


    h1_tags = soup.find_all("h1")
    results["h1_count"] = len(h1_tags)
    results["h1_headings"] = [
        heading.get_text(strip=True) for heading in h1_tags
    ]

    results["h1_status"] =(
        "Missing" if len(h1_tags)==0
        else "Multiple H1 headings" if len(h1_tags)>1
        else "Very Noice"
    )




    images = soup.find_all("img")

    missing_alt =[
        img for img in images if not img.has_attr("alt")

    ]

    empty_alt = [
        img for img in images if img.has_attr("alt") and not img["alt"].strip()

    ]
    
    results["total_images"]= len(images)
    results["missing_alt"]= len(missing_alt)
    results["empty_alt"] = len(empty_alt)




    links = soup.find_all("a",href=True)
    internal_links = 0
    external_links = 0


    base_domain = urlparse(page_url).netloc
    for link in links:
        absolute_url = urljoin(page_url,link["href"])
        link_domain = urlparse(absolute_url).netloc




        if link_domain == base_domain:
            internal_links += 1
        else:
            external_links += 1

    results["internal_links"] = internal_links
    results["external_links"] = external_links
    return results

























