
import re

from app.services.query_analyzer import analyze_query
from app.services.query_generator import generate_search_queries
from app.services.search_service import search_prospects
from app.services.prospect_ranker import rank_and_deduplicate
from app.services.prospect_extractor import extract_prospects
from app.services.cache import get_cached_result, set_cached_result


async def discover(query: str) -> list:

    # 1. Check cache before making external API calls
    cache_key = query.strip().lower()

    cached_result = get_cached_result(cache_key)

    if cached_result is not None:
        print("CACHE HIT:", cache_key)
        return cached_result

    print("CACHE MISS:", cache_key)

    # 2. Analyze natural language query
    analysis = await analyze_query(query)

    # 3. Generate platform-specific search queries
    search_queries = generate_search_queries(analysis)

    # 4. Search across platforms
    all_results = []

    for item in search_queries:
        try:
            results = search_prospects(
                item["query"],
                max_results=5
            )

            all_results.extend(results)

        except Exception as error:
            print(
                f"Search failed for {item['platform']}: {error}"
            )

    # 5. Rank and deduplicate search results
    ranked_results = rank_and_deduplicate(
        all_results,
        analysis
    )

    # 6. Extract relevant prospect profiles
    prospects = extract_prospects(
        ranked_results,
        analysis
    )

    # 7. Filter by requested location
    requested_location = (
        analysis.get("location") or ""
    ).lower()

    location_aliases = {
        "washington dc": [
            "washington dc",
            "washington, dc",
            "district of columbia",
            "washington d.c."
        ],
        "new york": [
            "new york",
            "nyc",
            "brooklyn",
            "manhattan",
            "queens",
            "bronx",
            "staten island"
        ],
        "london": [
            "london",
            "greater london"
        ],
        "ahmedabad": [
            "ahmedabad"
        ],
        "dubai": [
            "dubai"
        ],
        "delhi": [
            "delhi",
            "new delhi"
        ]
    }

    if requested_location:

        requested_city = next(
            (
                city for city in location_aliases
                if re.search(
                    rf"\b{re.escape(city)}\b",
                    requested_location
                )
            ),
            requested_location
        )

        aliases = location_aliases.get(
            requested_city,
            [requested_city]
        )

        def matches_location(location):
            if not location:
                return False

            normalized = re.sub(
                r"[^a-z0-9\s]",
                " ",
                location.lower()
            )

            normalized = " ".join(
                normalized.split()
            )

            return any(
                alias in normalized
                for alias in aliases
            )

        prospects = [
            prospect
            for prospect in prospects
            if matches_location(prospect.location)
        ]

    # 8. Filter according to requested target type
    target_type = analysis.get(
        "target_type",
        "individual"
    )

    if target_type == "individual":

        business_indicators = [
            "pvt ltd",
            "private limited",
            "limited",
            "company",
            "research",
            "agency",
            "technologies",
            "solutions"
        ]

        prospects = [
            prospect
            for prospect in prospects
            if not any(
                word in prospect.name.lower()
                for word in business_indicators
            )
        ]

    # 9. Save successful results in cache
    set_cached_result(
        cache_key,
        prospects
    )

    print("CACHE STORED:", cache_key)

    return prospects
