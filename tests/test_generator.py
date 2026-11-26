
from app.services.query_generator import generate_search_queries

analysis = {
    "audience": "marketing managers",
    "interest": "AI automation",
    "location": "Delhi",
    "target_type": "individual"
}

queries = generate_search_queries(analysis)

for item in queries:
    print(f"\n{item['platform']}:")
    print(item["query"])
