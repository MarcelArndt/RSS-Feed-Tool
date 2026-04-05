import feedparser
from urllib.parse import urlparse
import subprocess

class RSS_Feeder:
    def __init__(self, source, Option):
        self.genre = Option.genre or None
        self.output = Option.output or None
        self.name = Option.name or None
        self.id = Option.id or None
        self.favorite:bool = Option.favorite or False
        self.source:str = source
        self.feed = None
        self.title = None
        self.description = None

    def init(self):
        self.source = self.filter_url(self.source)
        self.feed = self.pull_feed(self.source)
        self.set_meta_data(self.feed)

    ###########################
    ######    Setter    #######
    ########################### 

    def set_title(self, new_title):
        self.title = str(new_title)

    def set_genre(self, new_genre=None):
        if new_genre == None:
            self.genre = None
        else:
            self.genre = str(new_genre)

    def set_source(self, new_source=None):
        if new_source == None:
            self.source = None
        else:
            self.source = str(new_source)

    def set_name(self, new_name=None):
        if new_name == None:
            self.name = None
        else:
            self.name = str(new_name)

    def set_output(self, new_output):
        self.output = str(new_output)
    
    def set_favorite(self, new_value=None):
        if new_value == None or not isinstance(new_value, bool):
             self.favorite = not self.favorite
        else:
            self.favorite = new_value

    def set_id(self, new_id=None):
        if new_id == None:
            self.id = None
        else:
            self.id = str(new_id)

    def set_description(self, new_description):
        self.description = str(new_description)


    def set_meta_data(self, feed_source):
        self.description = feed_source.feed.get('description') or None
        self.title = feed_source.feed.get('title') or None

    ###########################
    #######   Methods   #######
    ########################### 

    def filter_url(self, source):
        url = str(source)
        try:
            url = self.filter_for_youtube(url)
            url = self.filter_is_url_valid(url)
            if url == None:
                print('Keine gültige RSS URL')
            return url
        except:
            print('ERROR: Input ist keine gültige URL.')
            return None


    def filter_is_url_valid(self, url):
        url_parsed = urlparse(url)
        if all([url_parsed.scheme, url_parsed.netloc, url_parsed.path]):
            return url
        else:
            return None


    def filter_for_youtube(self, url):
        parsed_url = urlparse(url)
        if parsed_url.netloc == "www.youtube.com" and self.is_url_youtube_channel(parsed_url):
            url = self.get_youtube_rss_by_channel_url(url)
            self.set_source(url)
            return url
        elif parsed_url.netloc == "www.youtube.com":
            print('ERROR:Url ist kein gültiger Youtube-Channel')
            return None
        return url


    def is_url_youtube_channel(self, urlparse):
        return any([
            urlparse.path.startswith("/@"),
            urlparse.path.startswith("/channel/"),
            urlparse.path.startswith("/c/"),
            urlparse.path.startswith("/user/"),
        ])


    def pull_feed(self, source):
        if len(source) <= 0 or None:
            print('ERROR: Keine Url vorhanden. RSS-Request wird übersprungen.')
            return
        feed = None
        newset_feed = feedparser.parse(source)
        if newset_feed.status == 200:
            feed = newset_feed
        else:
            print('ERROR: Fehler beim Abrufen des Feeds')
            return
        return feed
    

    def update_news(self):
        self.feed = self.pull_feed(self.sources)
    

    def update_meta_data(self):
        self.set_meta_data(self.pull_feed(self.sources))

    ###########################
    #######   Getter   ########
    ########################### 

    def get_feed(self):
        print(self.feed)
        return self.feed 
        
    def get_meta_data(self):
        meta_data_obj =  {
            'title' : self.title or "None",
            'description' : self.description or "None",
            'genre' : self.genre or "None",
            'source' : self.source or "None",
        }
        return meta_data_obj 
    
    def get_youtube_rss_by_channel_url(self, url):
        result = subprocess.run(
                ["yt-dlp", "--print", "%(channel_id)s", "--playlist-end", "1", url],
                capture_output=True, text=True, check=True
            )
        channel_id = result.stdout.strip()
        return f"https://www.youtube.com/feeds/videos.xml?channel_id={channel_id}"