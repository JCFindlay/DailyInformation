import httpx
import json
import datetime as dt

r = httpx.get(
    "https://hn.algolia.com/api/v1/search_by_date",
    params={
        "tags": "story",
        "query": "ML",
        "numericFilters": f"points>{3},created_at_i>{dt.datetime(2026,6,1)}",
        "typoTolerance": "false",
        "attributesToHighlight": "",
        "hitsPerPage": 50,
    },
    timeout=10,
)
hits = r.json()["hits"]

with open('tests/golden_files/data.json', 'w') as f:
    json.dump(hits, f)

