def format_citations(results):
    citations = []

    for r in results:
        citations.append({
            "title": r.get("title"),
            "url": r.get("url")
        })

    return citations