
import asyncio
from app.services.query_analyzer import analyze_query


async def main():
    query = "Find marketing managers in Delhi interested in AI automation"

    print("User Query:", query)
    print("\nAnalyzing query...\n")

    try:
        result = await analyze_query(query)

        print("AI Analysis Result:")
        print(result)

    except Exception as error:
        print("Error:", error)


if __name__ == "__main__":
    asyncio.run(main())
