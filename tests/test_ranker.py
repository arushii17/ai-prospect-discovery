
from app.services.search_service import search_prospects
from app.services.prospect_ranker import rank_and_deduplicate


def main():
    analysis = {
        "audience": "marketing managers",
        "interest": "AI automation",
        "location": "Delhi",
        "target_type": "individual"
    }

    query = 'site:linkedin.com/in "marketing manager" "Delhi"'

    print("Searching for prospects...\n")

    results = search_prospects(query, max_results=10)

    ranked_results = rank_and_deduplicate(
        results,
        analysis
    )

    print(f"Unique prospects: {len(ranked_results)}\n")

    for index, result in enumerate(ranked_results, start=1):
        print(f"{index}. {result.get('title')}")
        print(f"Relevance Score: {result['relevance_score']}/100")
        print(f"URL: {result.get('url')}")
        print("-" * 60)


if __name__ == "__main__":
    main()
