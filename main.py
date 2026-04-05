from rs_feed import RSS_Feeder

heise_rss = RSS_Feeder("https://www.youtube.com/@heise-ct", "Youtube")
heise_rss.init()
heise_rss.get_feed()