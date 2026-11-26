def generate_search_queries(analysis: dict) -> list:
    audience = analysis.get("audience") or ""
    interest = analysis.get("interest") or ""
    location = analysis.get("location") or ""
    target_type = analysis.get("target_type", "individual")

    # Broaden common audience descriptions
    audience_variations = {
        "football lovers": "football fans OR soccer fans OR football supporters",
        "cricket lovers": "cricket fans OR cricket enthusiasts",
        "startup founders": "startup founder OR startup CEO OR entrepreneur",
        "digital marketing agency owners": "digital marketing agency founder OR agency owner",
        "restaurant owners": "restaurant owner OR restaurant founder OR restaurant business"
    }

    audience_lower = audience.lower()

    search_audience = audience_variations.get(
        audience_lower,
        audience
    )

    # Avoid repeating the same interest
    if interest.lower() in audience_lower:
        base_query = f"{search_audience} {location}"
    else:
        base_query = f"{search_audience} {interest} {location}"

    platform_domains = {
        "LinkedIn": "site:linkedin.com/in",
        "X": "site:x.com",
        "YouTube": "site:youtube.com",
        "Instagram": "site:instagram.com",
        "Facebook": "site:facebook.com",
        "Threads": "site:threads.net"
    }

    queries = [
        {
            "platform": "Google",
            "query": base_query
        }
    ]

    for platform, domain in platform_domains.items():
        queries.append({
            "platform": platform,
            "query": f'{domain} {search_audience} {location}'
        })

    queries.append({
        "platform": "Email",
        "query": f'{search_audience} {location} public business contact email'
    })

    queries.append({
        "platform": "WhatsApp",
        "query": f'{search_audience} {location} public WhatsApp business contact'
    })

    return queries