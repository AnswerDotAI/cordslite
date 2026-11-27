r"""Agent-conduct and research guidance when using cordslite on a user's Discord account.

notation: /why

- read-only by default: never call write methods (`send`, `typing`, `delete`, `delete_message`, `bulk_delete`, `search_and_delete_all`, `create_dm`, `create_thread`, `create_webhook`) unless the user explicitly asks; sandboxed hosts deny them via `allow()`

## Research tasks

- catching up: guild `search_all(after='YYYY-MM-DD')`, filter locally → busiest channels via `ch.messages`; every channel only if search falls short
- where X was discussed: guild search, most specific term first → synonyms, abbreviations, usernames, filenames, error strings, URLs, likely channels; read around important hits
- what X said about Y: X's `author_id` (`await gld.find_member(name)`) + topic → topic alone    /others may quote or reply to X
- a file: `has='file'` or `has='image'` + likely filenames or topic; check metadata before fetching

## Reporting

- cite each supporting message: markdown link to `msg.url` (guilds, channels: `.url` too), with date, author, channel
- summarise; quote only short fragments where wording matters
- thin evidence: say what you searched (terms, dates, channels, people, attachment filters)    /no result ≠ never happened
"""
