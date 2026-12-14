from jriverApi.media_server import MediaServer, ApiMediaServer
from jriverApi.model import Zone, MediaFile
from jriverApi.api import alive
import jriverApi.api.library as library
import jriverApi.api.playback as playback
import jriverApi.api.file as file
import jriverApi.api.files as files
import jriverApi.api.recipes as recipes


def get_media_server_light(
    access_key: str, username: str, password: str
) -> MediaServer:
    """Returns an instance of media server with the given parameters.

    This is mainly syntactical sugar for people that only want to import jriverApi
    and be done with it.
    """
    return MediaServer(access_key, username, password)


def get_media_server(access_key: str, username: str, password: str) -> ApiMediaServer:
    """Returns an instance of media server with the given parameters.

    This is mainly syntactical sugar for people that only want to import jriverApi
    and be done with it.
    """
    return ApiMediaServer(access_key, username, password)
