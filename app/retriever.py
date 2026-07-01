import json


def load_catalog():

    with open(
        "data/shl_catalog.json",
        "r",
        encoding="utf-8"
    ) as f:

        return json.load(f)


def retrieve(query):

    query = query.lower()

    catalog = load_catalog()

    results = []

    keywords = query.split()

    for item in catalog:

        text = (
            item["name"]
            + " "
            + item.get("test_type", "")
        ).lower()

        score = 0

        for word in keywords:

            if word in text:
                score += 1

        if score > 0:

            results.append((score, item))

    results.sort(reverse=True, key=lambda x: x[0])

    return [x[1] for x in results[:10]]