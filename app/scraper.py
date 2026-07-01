import json
from pathlib import Path
from playwright.sync_api import sync_playwright

BASE_URL = "https://www.shl.com/solutions/products/product-catalog/"


def scrape_catalog():
    assessments = []

    with sync_playwright() as p:

        browser = p.chromium.launch(headless=True)

        page = browser.new_page()

        page.goto(BASE_URL, wait_until="networkidle")

        page.wait_for_timeout(5000)

        links = page.locator("a")

        count = links.count()

        print(f"Found {count} links")

        for i in range(count):

            try:

                text = links.nth(i).inner_text().strip()

                href = links.nth(i).get_attribute("href")

                if (
                    text
                    and len(text) > 2
                    and href
                ):

                    if href.startswith("/"):

                        href = "https://www.shl.com" + href

                    if "/products/" in href:

                        assessments.append({
                            "name": text,
                            "url": href,
                            "test_type": "Unknown"
                        })

            except:
                pass

        browser.close()

    unique = []

    seen = set()

    for item in assessments:

        if item["url"] not in seen:

            seen.add(item["url"])

            unique.append(item)

    Path("data").mkdir(exist_ok=True)

    with open(
        "data/shl_catalog.json",
        "w",
        encoding="utf-8"
    ) as f:

        json.dump(unique, f, indent=4)

    print(f"Saved {len(unique)} assessments")


if __name__ == "__main__":
    scrape_catalog()