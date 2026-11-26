
import re
from urllib.parse import urlsplit

from app.schemas import Prospect, SocialLink


# --------------------------------------------------
# 1. Identify supported social media profile URLs
# --------------------------------------------------

def identify_profile(url: str):
    try:
        parsed = urlsplit(url.strip())
    except ValueError:
        return None

    if parsed.scheme.lower() != "https":
        return None

    host = (parsed.hostname or "").lower()
    path = parsed.path.strip("/")

    if host.endswith("linkedin.com"):
        if path.startswith("in/"):
            return "LinkedIn"
        return None

    if host in {
        "x.com", "www.x.com",
        "twitter.com", "www.twitter.com"
    }:
        if path and "/" not in path and path.lower() not in {
            "home", "explore", "search", "i", "intent"
        }:
            return "X"
        return None

    if host.endswith("instagram.com"):
        if (
            path
            and "/" not in path
            and path.lower() not in {
                "reel", "reels", "p", "stories", "explore"
            }
        ):
            return "Instagram"
        return None

    if host.endswith("youtube.com"):
        if path.startswith("@") or path.startswith(
            ("channel/", "c/", "user/")
        ):
            return "YouTube"
        return None

    if host.endswith("facebook.com"):
        if (
            path
            and "/" not in path
            and path.lower() not in {
                "watch", "groups", "marketplace",
                "events", "pages", "share"
            }
        ):
            return "Facebook"
        return None

    if host.endswith("threads.net"):
        if path.startswith("@") and "/post/" not in path:
            return "Threads"
        return None

    return None


# --------------------------------------------------
# 2. Check relevance using evidence in search results
# --------------------------------------------------

def has_relevant_evidence(text: str, analysis: dict) -> bool:

    text = text.lower()

    audience = (analysis.get("audience") or "").lower()
    interest = (analysis.get("interest") or "").lower()

    owner_terms = [
        "owner",
        "founder",
        "co-founder",
        "cofounder",
        "ceo",
        "president",
        "proprietor",
        "managing director"
    ]

    # Digital marketing agency owners
    if "agency" in audience and "marketing" in audience:

        has_role = any(
            term in text for term in owner_terms
        )

        has_domain = any(
            term in text for term in [
                "digital marketing",
                "marketing agency",
                "advertising agency",
                "media agency"
            ]
        )

        return has_role and has_domain

    # Startup founders
    if "startup" in audience or "founder" in audience:

        has_role = any(
            term in text for term in [
                "founder",
                "co-founder",
                "cofounder",
                "startup ceo"
            ]
        )

        has_domain = any(
            term in text for term in [
                "startup",
                "start-up",
                "entrepreneur",
                "venture"
            ]
        )

        return has_role and has_domain

    # Restaurant owners
    if "restaurant" in audience:

        has_role = any(
            term in text for term in owner_terms
        )

        has_domain = any(
            term in text for term in [
                "restaurant",
                "hospitality",
                "food and beverage",
                "food & beverage",
                "f&b",
                "dining"
            ]
        )

        return has_role and has_domain

    # Fans, lovers and enthusiasts
    if any(
        term in audience
        for term in [
            "lover", "fan", "enthusiast", "supporter"
        ]
    ):

        fan_terms = [
            "fan",
            "fans",
            "lover",
            "lovers",
            "enthusiast",
            "enthusiasts",
            "supporter",
            "supporters"
        ]

        interest_terms = [
            word
            for word in re.findall(
                r"[a-zA-Z]+",
                interest
            )
            if len(word) > 2
        ]

        has_fan_evidence = any(
            term in text for term in fan_terms
        )

        has_interest_evidence = any(
            term in text for term in interest_terms
        )

        return has_fan_evidence and has_interest_evidence

    # General fallback
    audience_terms = [
        word
        for word in re.findall(
            r"[a-zA-Z]+",
            audience
        )
        if len(word) > 2
    ]

    return any(
        term in text for term in audience_terms
    )


# --------------------------------------------------
# 3. Calculate internal evidence score
# --------------------------------------------------

def calculate_evidence_score(
    text: str,
    analysis: dict
) -> int:

    text = text.lower()

    audience = (analysis.get("audience") or "").lower()
    interest = (analysis.get("interest") or "").lower()

    score = 0

    if has_relevant_evidence(text, analysis):
        score += 60

    interest_terms = [
        word
        for word in re.findall(
            r"[a-zA-Z]+",
            interest
        )
        if len(word) > 2
    ]

    if interest_terms:
        matches = sum(
            1 for term in interest_terms
            if term in text
        )

        score += round(
            (matches / len(interest_terms)) * 40
        )

    return min(score, 100)


# --------------------------------------------------
# 4. Extract a readable profile name
# --------------------------------------------------

def clean_profile_name(title: str) -> str:

    name = re.split(
        r"\s+on\s+(?:Instagram|Facebook|LinkedIn|YouTube|X|Threads)",
        title,
        maxsplit=1,
        flags=re.IGNORECASE
    )[0]

    name = re.sub(
        r"\s*[•|]\s*(?:Threads|Say more).*$",
        "",
        name,
        flags=re.IGNORECASE
    )

    name = re.sub(
        r"\s*\(@[^)]*\)",
        "",
        name
    )

    name = re.split(
        r"\s[-|]\s",
        name,
        maxsplit=1
    )[0]

    return name.strip()


# --------------------------------------------------
# 5. Extract one prospect
# --------------------------------------------------

def extract_prospect(result: dict, analysis: dict):

    title = result.get("title", "").strip()
    content = result.get("content", "").strip()
    url = result.get("url", "").strip()

    if not title or not url:
        return None

    platform = identify_profile(url)

    if not platform:
        return None

    combined_text = f"{title} {content}"

    target_type = analysis.get(
        "target_type",
        "individual"
    )

    # Apply evidence filtering to individual prospects
    if target_type == "individual":

        evidence_score = calculate_evidence_score(
            combined_text,
            analysis
        )

        if evidence_score < 60:
            return None

    # Clean profile name
    name = clean_profile_name(title)

    if not name:
        return None

    # Reject generic or clearly non-person profile titles
    generic_names = {
        "home",
        "login",
        "sign up",
        "search",
        "explore",
        "watch"
    }

    if name.lower() in generic_names:
        return None

    # Extract explicitly stated location
    location_match = re.search(
        r"Location:\s*([^|\n]+)",
        content,
        re.IGNORECASE
    )

    location = (
        location_match.group(1).strip()
        if location_match
        else None
    )

    return Prospect(
        name=name,
        location=location,
        social_link=[
            SocialLink(
                platform=platform,
                link=url
            )
        ]
    )


# --------------------------------------------------
# 6. Extract multiple prospects
# --------------------------------------------------

def extract_prospects(
    results: list,
    analysis: dict
) -> list:

    prospects = []

    for result in results:

        prospect = extract_prospect(
            result,
            analysis
        )

        if prospect:
            prospects.append(prospect)

    return merge_duplicate_prospects(prospects)


# --------------------------------------------------
# 7. Merge duplicate profiles carefully
# --------------------------------------------------

def merge_duplicate_prospects(
    prospects: list
) -> list:

    merged = {}

    for prospect in prospects:

        clean_name = prospect.name.strip()

        normalized_name = re.sub(
            r"[^a-z0-9]",
            "",
            clean_name.lower()
        )

        if not normalized_name:
            continue

        location = (
            prospect.location or ""
        ).strip().lower()

        # Use normalized name as the primary key
        key = normalized_name

        existing = merged.get(key)

        # Do not merge people with conflicting known locations
        if existing:

            old_location = (
                existing.location or ""
            ).strip().lower()

            if (
                old_location
                and location
                and old_location != location
            ):
                key = normalized_name + "_" + location
                existing = merged.get(key)

        if not existing:

            merged[key] = Prospect(
                name=clean_name,
                location=prospect.location,
                social_link=list(prospect.social_link)
            )

            continue

        # Fill missing location
        if not existing.location and prospect.location:
            existing.location = prospect.location

        # Add new social profiles without duplicates
        existing_links = {
            (link.platform, link.link)
            for link in existing.social_link
        }

        for link in prospect.social_link:

            if (
                link.platform,
                link.link
            ) not in existing_links:

                existing.social_link.append(link)

                existing_links.add(
                    (link.platform, link.link)
                )

    return list(merged.values())
