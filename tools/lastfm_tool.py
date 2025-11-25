import asyncio
import datetime
from html import parser
import os
from random import choice
import requests

from agno.agent import Agent
from agno.models.google import Gemini
from agno.tools.duckduckgo import DuckDuckGoTools
from agno.tools.knowledge import KnowledgeTools
from agno.tools import Toolkit
from agno.knowledge.chunking.fixed import FixedSizeChunking
from agno.knowledge.embedder.google import GeminiEmbedder
from agno.knowledge.knowledge import Knowledge
from agno.knowledge.reader.pdf_reader import PDFReader
from agno.vectordb.chroma import ChromaDb


# Username to be used as default
base_username = "DingleMachado"


# Creating utility tools class
class UtilityTool(Toolkit):
    def __init__(self):
        super().__init__(
            name="utility_tool",
            tools=[
                self.pick_random,
                self.get_current_date,
                self.get_chart_range,
                self.date_to_unix,
            ],
        )

    def pick_random(self, list_of_objects: list[str]) -> str:
        """Get a random element from a list"""
        return choice(list_of_objects)

    def get_current_date(self) -> datetime:
        """Return the current date and time"""
        return datetime.now()

    def get_chart_range(self, range_from, range_to) -> tuple:
        """Get the timestamp range for the charts"""
        timestamp_range = range_from["from"], range_to["to"]
        return timestamp_range

    def date_to_unix(self, date_str):
        """Convert date string (in 'yyyy-mm-dd' format) to UNIX timestamp"""
        dt = parser.parse(date_str)
        return int(datetime.time.mktime(dt.timetuple()))

# Creating Last.FM tools class
class LastFmTool(Toolkit):
    def __init__(self, api_key):
        super().__init__(
            name="lastfm_tool",
            tools=[
                self.get_recent_tracks,
                self.get_top_tracks,
                self.get_top_artists,
                self.get_top_albums,
                self.get_weekly_chart_list,
                self.get_weekly_track_chart,
                self.get_weekly_artist_chart,
                self.get_weekly_album_chart,
                self.get_loved_tracks,
                self.get_friends,
            ],
        )
        self.base_url = "https://ws.audioscrobbler.com/2.0/"
        self.api_key = api_key

    def get_recent_tracks(self, user: str, limit: int) -> str:
        """Get user's most recent scrobbled tracks"""
        params = {
            "method": "user.getRecentTracks",
            "user": user,
            "limit": limit,
            "api_key": self.api_key,
            "format": "json",
        }
        r = requests.get(self.base_url, params=params)
        r.raise_for_status()
        data = r.json()
        tracks = data.get("recenttracks", {}).get("track", [])
        return [
            f"{t['artist']['#text']} - {t['name']}" for t in tracks
        ]

    def get_top_tracks(self, user: str, period: str, limit: int) -> str:
        """Get user's most listened tracks"""
        params = {
            "method": "user.getTopTracks",
            "user": user,
            "period": period,
            "limit": limit,
            "api_key": self.api_key,
            "format": "json",
        }
        r = requests.get(self.base_url, params=params)
        r.raise_for_status()
        data = r.json()
        albums = data.get("toptracks", {}).get("track", [])
        return [
            f"{a['name']} - {a['artist']} ({a['playcount']} plays)" for a in albums
        ]

    def get_top_artists(self, user: str, period: str, limit: int) -> str:
        """Get user's most listened artists"""
        params = {
            "method": "user.getTopArtists",
            "user": user,
            "period": period,
            "limit": limit,
            "api_key": self.api_key,
            "format": "json",
        }
        r = requests.get(self.base_url, params=params)
        r.raise_for_status()
        data = r.json()
        artists = data.get("topartists", {}).get("artist", [])
        return [f"{a['name']} ({a['playcount']} plays)" for a in artists]

    def get_top_albums(self, user: str, period: str, limit: int) -> str:
        """Get user's most listened albums"""
        params = {
            "method": "user.getTopAlbums",
            "user": user,
            "period": period,
            "limit": limit,
            "api_key": self.api_key,
            "format": "json",
        }
        r = requests.get(self.base_url, params=params)
        r.raise_for_status()
        data = r.json()
        albums = data.get("topalbums", {}).get("album", [])
        return [
            f"{a['name']} - {a['artist']} ({a['playcount']} plays)" for a in albums
        ]

    def get_weekly_track_chart(self, user: str, ts_from: str, ts_to:str) -> str:
        """Get a track chart for a user profile, for a given date range. If no date range is supplied, it will return the most recent track chart for this user."""
        params = {
            "method": "user.getWeeklyTrackChart",
            "user": user,
            "from": ts_from,
            "to": ts_to,
            "api_key": self.api_key,
            "format": "json",
        }
        r = requests.get(self.base_url, params=params)
        r.raise_for_status()
        data = r.json()
        tracks = data.get("weeklytrackchart", {}).get("track", [])
        return [
            f"{t['name']} - {t['artist']['#text']} ({t['playcount']} plays)" for t in tracks
        ]

    def get_weekly_artist_chart(self, user: str, ts_from: str, ts_to:str) -> str:
        """Get an artist chart for a user profile, for a given date range. If no date range is supplied, it will return the most recent artist chart for this user."""
        params = {
            "method": "user.getWeeklyArtistChart",
            "user": user,
            "from": ts_from,
            "to": ts_to,
            "api_key": self.api_key,
            "format": "json",
        }
        r = requests.get(self.base_url, params=params)
        r.raise_for_status()
        data = r.json()
        artists = data.get("weeklyartistchart", {}).get("artist", [])
        return [
            f"{a['name']} ({a['playcount']} plays)" for a in artists
        ]

    def get_weekly_album_chart(self, user: str, ts_from: str, ts_to:str) -> str:
        """Get an album chart for a user profile, for a given date range. If no date range is supplied, it will return the most recent album chart for this user."""
        params = {
            "method": "user.getWeeklyAlbumChart",
            "user": user,
            "from": ts_from,
            "to": ts_to,
            "api_key": self.api_key,
            "format": "json",
        }
        r = requests.get(self.base_url, params=params)
        r.raise_for_status()
        data = r.json()
        album = data.get("weeklyalbumchart", {}).get("album", [])
        return [
            f"{t['name']} - {t['artist']['#text']} ({t['playcount']} plays)" for a in albums
        ]

    def get_weekly_chart_list(self, user: str) -> str:
        """Get a list of available charts for this user, expressed as date ranges which can be sent to the chart services."""
        params = {
            "method": "user.getWeeklyChartList",
            "user": user,
            "api_key": self.api_key,
            "format": "json",
        }
        r = requests.get(self.base_url, params=params)
        r.raise_for_status()
        data = r.json()
        charts = data["weeklychartlist"]["chart"]
        return charts

    def get_loved_tracks(self, user: str, limit: int) -> str:
        """Get user's loved tracks"""
        params = {
            "method": "user.getLovedTracks",
            "user": user,
            "api_key": self.api_key,
            "format": "json",
        }
        r = requests.get(self.base_url, params=params)
        r.raise_for_status()
        data = r.json()
        tracks = data.get("lovedtracks", {}).get("track", [])
        return [
            f"{t['name']} - {t['artist']['name']}" for t in tracks
        ]

    def get_friends(self, user: str) -> str:
        """Get user's friends list"""
        params = {
            "method": "user.getFriends",
            "user": user,
            "api_key": self.api_key,
            "format": "json",
        }
        r = requests.get(self.base_url, params=params)
        r.raise_for_status()
        data = r.json()
        friends = data.get("friends", {}).get("user", [])
        return [f"{f['name']} ({f['realname']})" for f in friends]
