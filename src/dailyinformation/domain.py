from dataclasses import dataclass 
import datetime as dt
from typing import Optional

@dataclass(frozen=True)
class FeedItem:
    url:str
    title:str
    published_at: dt.datetime
    body:str
    tags: Optional [list[str]] = None

@dataclass(frozen=True)
class Digest:
    date: dt.datetime
    items: tuple[FeedItem, ...] = ()

    @property
    def is_empty(self) -> bool:
        return not self.items

    @property 
    def has_none_content(self) -> bool:
        for item in self.items:
            if not item.body:
                return True

@dataclass(frozen=True)
class Watchlist:
    tickers: list[str]

def build_digest(feed_items: tuple[FeedItem, ...], now: dt.datetime) -> Digest:

    return Digest(now, feed_items)
    
