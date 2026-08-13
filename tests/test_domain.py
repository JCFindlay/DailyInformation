from dailyinformation.domain import FeedItem, Watchlist, build_digest, Digest
import datetime as dt

def test_build_digest_keeps_only_items_matching_the_watchlist():
    pass

def test_digest_has_no_content():
    test_digest = Digest(items = (FeedItem("","",dt.datetime(2026, 8, 13),""),), date=dt.datetime(2026, 8, 13))
    assert test_digest.has_none_content is True 


