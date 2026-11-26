
from app.services.search_service import search_prospects
from app.services.prospect_extractor import extract_prospects


def main():
    query = 'site:linkedin.com/in "marketing manager" "Delhi"'

    results = search_prospects(query, max_results=5)

    prospects = extract_prospects(results)

    print(f"\nExtracted {len(prospects)} prospects:\n")

    for prospect in prospects:
        print(prospect.model_dump())
        print("-" * 60)


if __name__ == "__main__":
    main()
