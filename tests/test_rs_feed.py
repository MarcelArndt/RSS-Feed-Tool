import pytest
from unittest.mock import patch, MagicMock
from rs_feed import RSS_Feeder

class TestFilterUrlBeforeFeed:
    feeder = RSS_Feeder.__new__(RSS_Feeder)

    def test_string_source(self):
        result = self.feeder.filter_url("https://example.com/feed")
        assert result == "https://example.com/feed"

    def test_not_string_source(self):
        result = self.feeder.filter_url(404)
        assert result == None

    def test_youtube_channel(self):
        result = self.feeder.filter_url("https://www.youtube.com/@tagesschau")
        assert result == "https://www.youtube.com/feeds/videos.xml?channel_id=UC5NOEUbkLheQcaaRldYW5GA"

    def test_youtube_not_channel(self):
        result = self.feeder.filter_url("https://www.youtube.com/watch?v=QwMFpi36DLw&list=PLkKDSXRppVa56gH8xlG8l-iRh8g73wvcF")
        assert result == None

class TestSetterGetter:

    def test_setter(self):
        feeder = RSS_Feeder("https://example.com/feed")
        feeder.set_title(1024)
        feeder.set_genre(['genre'])
        feeder.set_description(True)
        feeder.set_source("Url")
        meta_data = feeder.get_meta_data()
        assert meta_data == {
            'title' : "1024",
            'genre' : "['genre']",
            'description' : "True",
            'source' : "Url"
        }

class TestGetFeed:
    def test_simple_Rss_Feed(self):
        news_rss = RSS_Feeder('https://www.tagesschau.de/inland/regional/nordrheinwestfalen/index~rss2.xml','News')
        news_rss.init()
        meta_data = news_rss.get_meta_data()
        assert len(meta_data) == 4
    
    def test_youtube_Rss_Feed(self):
        news_rss = RSS_Feeder('https://www.youtube.com/@tagesschau','News')
        news_rss.init()
        meta_data = news_rss.get_meta_data()
        assert len(meta_data) == 4
