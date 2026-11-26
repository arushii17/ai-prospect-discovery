import re
from urllib.parse import urlsplit, urlunsplit


def normalize_url(url: str) -> str:
    parsed = urlsplit(url.strip())

    domain = parsed.netloc.lower()

    if domain.endswith("linkedin.com"):
        domain = "linkedin.com"

    path = parsed.path.rstrip("/").lower()

    return urlunsplit((
        parsed.scheme.lower(),
        domain,
        path,
        "",
        ""
    ))


def calculate_relevance_score(result: dict, analysis: dict) -> int:
    text = (
        result.get("title", "") + " " +
        result.get("content", "")
    ).lower()

    weights = {
        "audience": 50,
        "interest": 30,
        "location": 20
    }

    total_score = 0
    total_weight = 0

    for field, weight in weights.items():
        value = analysis.get(field)

        if not value:
            continue

        terms = re.findall(r"\b[a-zA-Z0-9]+\b", value.lower())
        terms = [term for term in terms if len(term) > 2]

        if not terms:
            continue

        matched = sum(1 for term in terms if term in text)
        field_score = matched / len(terms)

        total_score += field_score * weight
        total_weight += weight

    if total_weight == 0:
        return 0

    return round(total_score / total_weight * 100)


def rank_and_deduplicate(results: list, analysis: dict) -> list:
    unique_results = {}

    for result in results:
        url = result.get("url", "").strip()

        if not url:
            continue

        normalized_url = normalize_url(url)
        score = calculate_relevance_score(result, analysis)

        enriched_result = {
            **result,
            "relevance_score": score
        }

        if (
            normalized_url not in unique_results
            or score > unique_results[normalized_url]["relevance_score"]
        ):
            unique_results[normalized_url] = enriched_result

    return sorted(
        unique_results.values(),
        key=lambda item: item["relevance_score"],
        reverse=True
    )