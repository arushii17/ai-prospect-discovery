
from app.services.search_service import search_prospects


def main():
    query = 'site:linkedin.com/in "marketing manager" "Delhi"'

    print("Searching the web...")
    print("Query:", query)

    try:
        results = search_prospects(query, max_results=5)

        print(f"\nFound {len(results)} results:\n")

        for index, result in enumerate(results, start=1):
            print(f"{index}. {result.get('title')}")
            print("URL:", result.get("url"))
            print("Content:", result.get("content"))
            print("-" * 60)

    except Exception as error:
        print("Search failed:", error)


if __name__ == "__main__":
    main()
