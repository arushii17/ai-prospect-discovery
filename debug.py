import asyncio
from app.services.query_analyzer import analyze_query
from app.services.query_generator import generate_search_queries


queries = [
    "Football lovers in Washington DC in USA",
    "Digital marketing agency owners in New York USA",
    "Startup founders in London UK",
    "Cricket lovers in Ahmedabad India",
    "Restaurant owners in Dubai UAE"
]


async def main():
    for query in queries:
        print("\n" + "=" * 60)
        print("QUERY:", query)

        try:
            analysis = await analyze_query(query)
            print("ANALYSIS:", analysis)

            generated = generate_search_queries(analysis)

            print("GENERATED SEARCHES:")
            for item in generated:
                print(item["platform"], ":", item["query"])

        except Exception as error:
            print("ERROR:", error)


asyncio.run(main())