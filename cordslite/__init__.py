"""Modules:

- `cordslite.guidance`: Agent-conduct and research guidance when using cordslite on a user's Discord account.
- `cordslite.skill`: Minimal async Discord library: REST API (`DiscordClient`), WebSocket gateway (`GatewayClient`), command-routing `Bot`, and voice recording/playback."""

__version__ = "0.2.5"
from .core import *
from .gateway import *
