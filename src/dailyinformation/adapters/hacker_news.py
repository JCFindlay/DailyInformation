import httpx
import json
import datetime as dt
from ..domain import FeedItem


class hacker_news_adapter:

    def fetch(self, watchlist:list[str], since:dt.datetime) -> list[FeedItem]:
        params={
                    "tags": "story",
                    "query": "ML",
                    "numericFilters": f"points>{3},created_at_i>{dt.datetime(2026,6,1)}",
                    "typoTolerance": "false",
                    "attributesToHighlight": "",
                    "hitsPerPage": 50,
                },
        hits = self._get()          
        return self._to_items(hits)    

    def _get(self, watchlist:list[str], since:dt.datetime, params: dict, url:str, hn_points:int) -> list[dict]:
        hits = []
        for name in watchlist:
            this_param = params.copy()
            this_param['query'] = name
            this_param['numericFilters'] = f"points>{hn_points},created_at_i>{int(since.timestamp())}"
            hits.extend(httpx.get(url, params=this_param, timeout=10).json()["hits"])
        return hits

    def _to_items(self, hits: list[dict]) -> list[FeedItem]:
        return ""