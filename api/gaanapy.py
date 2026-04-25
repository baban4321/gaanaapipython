import aiohttp
from api.songs.songs import Songs
from api.albums.albums import Albums
from api.artists.artists import Artists
from api.trending.trending import Trending
from api.newreleases.newreleases import NewReleases
from api.charts.charts import Charts
from api.playlists.playlists import Playlists
from api import endpoints
from api.functions import Functions
from api.errors import Errors

class GaanaPy(Songs, Albums, Artists, Trending, NewReleases, Charts, Playlists):
    def __init__(self):
        self.aiohttp = None
        self.api_endpoints = endpoints
        self.functions = Functions()
        self.errors = Errors()
        self.info = False

    async def get_session(self):
        if self.aiohttp is None or self.aiohttp.closed:
            timeout = aiohttp.ClientTimeout(total=30)
            self.aiohttp = aiohttp.ClientSession(timeout=timeout)
        return self.aiohttp

    async def close(self):
        if self.aiohttp is not None and not self.aiohttp.closed:
            await self.aiohttp.close()

    def __await__(self):
        return self.async_init().__await__()
