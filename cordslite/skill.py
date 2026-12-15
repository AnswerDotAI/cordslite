r"""Minimal async Discord library: REST API (`DiscordClient`), WebSocket gateway (`GatewayClient`), command-routing `Bot`, and voice recording/playback.

notation: /why

Acting on a user's Discord account: MUST read `doc(cordslite.guidance)` (read-only by default; sandboxed hosts permit read methods only).

- auth: `DISCORD_BOT_TOKEN` (or `DISCORD_USER_TOKEN`); `dc = DiscordClient()`; `gld = await dc.guild(guild_id)`; ID unknown: `await dc.guilds()`

### Guild layout and messages (REST)

- start: `print(await gld.tree())`; topics hint where a conversation belongs, not exhaustively
- repeated lookups: map `await gld.channels()` by name or ID; `parent_id`: category; kinds: `ch.is_text`, `cordslite.core.ChannelType`
- threads: channels, absent from `gld.channels()`; any by ID: `await dc.thread(id)`; unknown `channel_id`: probably a thread
- search: newest first; prefer `'YYYY-MM-DD'` dates to snowflakes (clearer); hits are candidates    /can miss messages, give thin snippets, rank recent weak hits first
- `ch.search` skips that channel's threads: replies matter → `nothread=False`, or search guild
- complete history: `await ch.messages()`; answer depends on replies, decisions or order: read around hits (`await msg.around()`, `.before()`, `.after()`)    /snippets lack context
- `msg.content`: mentions as `@username`; `msg.raw_content`: Discord syntax; timestamps: strings (sort by `timestamp` before describing order); bots: `m.author.is_bot`
- `msg.attachments`: `filename`, `size`, `content_type`, `url`; `await att.fetch()` only when bytes are needed
- bookmarks: `await dc.saved_messages()` (user token); newest saved first; adds `saved_at`, `due_at`, `notes`; deleted/inaccessible skipped
- writes (outside read-only sandboxes): `ch.send`, `ch.typing`, `ch.create_thread`, `ch.create_webhook`, `dc.create_dm`, `msg.delete`, `ch.delete_message`, `ch.bulk_delete`, `ch.search_and_delete_all`

### Gateway, bot, and voice

- gateway (`cordslite.gateway`): `intents = Intent.GUILDS | Intent.GUILD_MESSAGES | Intent.MESSAGE_CONTENT`; `gc = GatewayClient(intents, dc)`; `await gc.start()`; `gc.on('MESSAGE_CREATE', handler)`; `await gc.stop()`
- bot (`cordslite.bot`, requires `cordslite[voice]`): `bot = Bot(intents)`; `@bot.cmd` registers `!name` commands (`async def echo(msg, args)`); `@bot.on_error` handles command errors (also stored in `bot.errors`)
- voice (`cordslite.voice`, requires `cordslite[voice]`): `vc = await bot.join_voice(vch)`; `vc.start_recording(path=...)` / `await vc.stop_recording()`; `await bot.leave_voice()`
"""

from pyskills.core import allow
from cordslite.core import (Attachment, Channel, Channels, DiscordClient,
                            Guild, Message, Messages)

__all__ = ['DiscordClient', 'Guild', 'Channel', 'Channels', 'Message', 'Messages', 'Attachment']

allow(DiscordClient.__init__,
      {DiscordClient: ['channel', 'thread', 'guild', 'guilds', 'saved_messages'],
       Guild: ['channels', 'search', 'search_all', 'find_member', 'members', 'tree', 'threads', 'url'],
       Channel: ['messages', 'search', 'search_all', 'threads', 'url'],
       Message: ['before', 'after', 'around', 'attachments', 'url'],
       Attachment: ['fetch']})
