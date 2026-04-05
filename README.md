# RSS Feed Tool

Ein Python-Tool zum Abrufen und Verwalten von RSS-Feeds, inklusive YouTube-Channel-Unterstützung. Gedacht als Basis für ein späteres Django-REST-Backend. Es soll ein persönliches Tool als Alternative zur News- und Informationsgewinnung gegenüber Google News und anderen herkömmlichen Social-Media-Plattformen werden, da diese stark mit Werbung ablenken oder Beiträge hinter einer Paywall verstecken. Dieses Projekt dient als Testbasis (MVP) für zukünftige Projekte.

## Features

- RSS-Feeds über URL abrufen (`feedparser`)
- YouTube-Channel-URLs automatisch in RSS-Feed-URLs umwandeln (via `yt-dlp`)
- URL-Validierung
- Metadaten (Titel, Beschreibung) aus Feed auslesen
- Feed-Objekte mit Eigenschaften wie `name`, `genre`, `favorite` verwalten

## Projektstruktur

```
RSS-Feed-Test-Porjekt/
├── main.py           # Beispiel-Verwendung
├── rs_feed.py        # RSS_Feeder Klasse
├── tests/
│   └── test_rs_feed.py
├── conftest.py
└── README.md
```

## Voraussetzungen

```bash
pip install feedparser
```

Außerdem muss [`yt-dlp`](https://github.com/yt-dlp/yt-dlp) installiert und im PATH verfügbar sein (wird für YouTube-Channels benötigt).

## Verwendung

```python
from rs_feed import RSS_Feeder

feed = RSS_Feeder("https://www.tagesschau.de/inland/index~rss2.xml")
feed.init()
feed.get_feed()

# YouTube-Channel wird automatisch in RSS-URL konvertiert
yt_feed = RSS_Feeder("https://www.youtube.com/@tagesschau")
yt_feed.init()
yt_feed.get_feed()
```

## Tests ausführen

```bash
pytest
```

---

## TODO: Migration zu Django REST Framework

### 1. Django Model erstellen

`RSS_Feeder`-Instanzvariablen als persistente Felder ins Model übernehmen:

```python
# models.py
class RssFeed(models.Model):
    source      = models.URLField(unique=True)
    name        = models.CharField(max_length=255, blank=True, null=True)
    genre       = models.CharField(max_length=255, blank=True, null=True)
    favorite    = models.BooleanField(default=False)
    title       = models.CharField(max_length=255, blank=True, null=True)
    description = models.TextField(blank=True, null=True)
    created_at  = models.DateTimeField(auto_now_add=True)
    updated_at  = models.DateTimeField(auto_now=True)
```

> Die eigentlichen Feed-Artikel (Einträge) **nicht** in die DB — die werden zur Laufzeit gefetcht.

---

### 2. `rs_feed.py` als `utils.py` auslagern

Die reinen Logik-Funktionen in `utils.py` verschieben:

- `filter_url()`
- `filter_is_url_valid()`
- `filter_for_youtube()`
- `is_url_youtube_channel()`
- `get_youtube_rss_by_channel_url()`
- `pull_feed()`

---

### 3. Service-Schicht erstellen

---

### 4. Serializer erstellen

---

### 5. ViewSet / API-Endpoints

Geplante Endpoints:

| Methode | URL | Beschreibung |
|--------|-----|--------------|
| GET | `/api/feeds/` | Alle Feeds auflisten |
| POST | `/api/feeds/` | Neuen Feed hinzufügen |
| GET | `/api/feeds/{id}/` | Feed-Details |
| PATCH | `/api/feeds/{id}/` | Feed bearbeiten (name, genre, favorite...) |
| DELETE | `/api/feeds/{id}/` | Feed löschen |
| GET | `/api/feeds/{id}/entries/` | Aktuelle Artikel fetchen (via Service + Cache) |

---

### 6. YouTube-Subprocess asynchron ausführen

`get_youtube_rss_by_channel_url()` blockiert aktuell den Request (Subprocess-Aufruf).
Im Django-Backend mit **Celery** auslagern:

---

### Checkliste

- [ ] Django-Projekt + DRF installieren (`djangorestframework`)
- [ ] `RssFeed`-Model anlegen und migrieren
- [ ] `rs_feed.py` → `utils.py` (reine Logik-Funktionen)
- [ ] `services.py` mit Cache-Logik
- [ ] Serializer für `RssFeed`
- [ ] ViewSet + Router + URLs
- [ ] Celery für YouTube-URL-Auflösung (optional, aber empfohlen)
- [ ] Bestehende Tests auf neue Struktur anpassen