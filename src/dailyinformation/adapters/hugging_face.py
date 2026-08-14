import fetch as fetch
from ..domain import FeedItem

def fetch(self, watchlist, since) -> list[FeedItem]:
    hits = self._get(...)          # HTTP. Untested.
    return self._to_items(hits)    # pure dict -> FeedItem. Tested.

def _to_items(self, hits: list[dict]) -> list[FeedItem]:
    ...