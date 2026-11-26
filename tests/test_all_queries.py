import asyncio
from app.services.discovery_service import discover


queries = [
    "Football lovers in Washington DC in USA",
    "Digital marketing agency owners in New York USA",
    "Startup founders in London UK",
    "Cricket lovers in Ahmedabad India",
    "Restaurant owners in Dubai UAE"
]


async def main():
    for query in queries:
        print("\n" + "=" * 70)
        print("QUERY:", query)
        print("=" * 70)

        try:
            prospects = await discover(query)

            print("TOTAL PROSPECTS:", len(prospects))

            for prospect in prospects:
                print({
                    "name": prospect.name,
                    "location": prospect.location,
                    "social_link": [
                        {
                            "platform": link.platform,
                            "link": link.link
                        }
                        for link in prospect.social_link
                    ]
                })

        except Exception as error:
            print("ERROR:", error)


asyncio.run(main())