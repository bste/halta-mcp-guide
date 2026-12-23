# Halta MCP Server Guide

Halta is a motorhome assistant for all of Europe. This repository is the setup guide for its **public MCP server**
and holds plugins that add the server to Claude Code, Cursor, Gemini CLI, VS Code and GitHub Copilot for you.
It contains no server code.

- **Address:** `https://mcp.halta.camp/public` (Streamable HTTP)
- **No account, no API key, no sign-in.** Read-only tools with public data.
- **Website:** https://halta.camp · **Ask Halta in the browser:** https://halta.camp/chat/ · **Developers:** https://halta.camp/developers/

## Contents

- [What you can do](#what-you-can-do)
- [Limits and privacy](#limits-and-privacy)
- [Connect your client](#connect-your-client)
- [Prompting](#prompting)
- [Tools](#tools)
- [Rules for your agent](#rules-for-your-agent)
- [Troubleshooting](#troubleshooting)
- [Maintaining this repository](#maintaining-this-repository)
- [Links](#links)

## What you can do

Ask an AI assistant questions a motorhome traveller has, and it answers from Halta's data instead of from memory:

- **Where to stay:** campsites and motorhome stopovers (Stellplatz, aire, area di sosta) near any point in Europe, with fee, electricity and opening hours where they are mapped.
- **Services:** dump stations (emptying the cassette, grey water), drinking water, fuel and LPG stations, public toilets.
- **Winter and skiing:** campsites and stopovers within 2 km of a ski area's valley lift stations, each with its nearest lift; fresh snow and night frost at the top of the lifts.
- **Weather:** forecast for 1–7 days at any point.
- **Routes:** road distance and estimated driving time for a car, a motorhome (height, width, length and weight), a bike or on foot, with toll sections and links to the official toll pages. Toll prices are not included.
- **Names and coordinates:** place names and addresses to coordinates and back.
- **Fuel prices:** Slovenia's weekly price caps ended on 15 December 2026, so the tool normally says there is no official price.

Coverage is Europe. Places are from OpenStreetMap and updated every week. Distances to places are straight-line.

## Limits and privacy

- All tools are read-only. Nothing is stored for you, and there is no user profile.
- The public address has one **shared daily limit** for all users. When it is used up, the tool answers with a plain sentence that says so; try again tomorrow, or ask at https://halta.camp/chat/.
- Routes have their own smaller daily cap.
- The server sees the coordinates and place names you ask about, in order to answer. It does not need your name or e-mail. See https://halta.camp/privacy/.
- Data: © OpenStreetMap contributors (ODbL) for places, Open-Meteo for weather. Show the attribution text that a tool returns.

## Connect your client

No sign-in is needed in any client.

### Claude (claude.ai, Claude Desktop) and ChatGPT

Use the Halta Camp connector from [Claude's directory](https://claude.ai/directory/halta-camp) and the Halta Camp plugin from [ChatGPT's directory](https://chatgpt.com/plugins/plugin_asdk_app_6b1c2f0cefd48191807fbe05de256f6e). Or add a custom connector by hand with the address `https://mcp.halta.camp/public` (Claude: Settings → Connectors → Add custom connector; no authentication).

### Claude Code

**With the plugin (recommended).** This repository is a Claude Code plugin marketplace. In Claude Code:

```
/plugin marketplace add bste/halta-mcp-guide
/plugin install halta@halta
```

From a terminal: `claude plugin marketplace add bste/halta-mcp-guide`, then `claude plugin install halta@halta`. The plugin adds the server and a skill that tells the model how to use the tools.

**Manual setup.**

```sh
claude mcp add --transport http halta https://mcp.halta.camp/public
```

Check the connection with `claude mcp list`; remove it with `claude mcp remove halta`.

### Codex (CLI and IDE extension)

```sh
codex mcp add halta --url https://mcp.halta.camp/public
```

The Codex IDE extension uses the same configuration as the CLI.

### Gemini CLI

Install the extension. It adds the server and loads the [agent rules](#rules-for-your-agent) from `GEMINI.md`:

```sh
gemini extensions install https://github.com/bste/halta-mcp-guide
```

Or add only the server:

```sh
gemini mcp add --transport http halta https://mcp.halta.camp/public
```

This writes the following to `~/.gemini/settings.json` (or `.gemini/settings.json` with `--scope project`):

```json
{
  "mcpServers": {
    "halta": {
      "httpUrl": "https://mcp.halta.camp/public"
    }
  }
}
```

Start `gemini` and run `/mcp` to list the server and its tools. Update the extension with `gemini extensions update halta`.

### VS Code (GitHub Copilot)

Install the plugin. It adds the server and stays up to date with this repository:

1. Make sure `chat.plugins.enabled` is on in VS Code settings.
2. Command Palette → **Chat: Install Plugin from Source** → enter `https://github.com/bste/halta-mcp-guide`.

Or add only the server:

```sh
code --add-mcp '{"name":"halta","type":"http","url":"https://mcp.halta.camp/public"}'
```

Or put this in `mcp.json` (Command Palette → **MCP: Open User Configuration**):

```json
{
  "servers": {
    "halta": {
      "type": "http",
      "url": "https://mcp.halta.camp/public"
    }
  }
}
```

In Copilot Chat, switch to **Agent** mode to use the tools.

### GitHub Copilot CLI

```sh
copilot plugin marketplace add bste/halta-mcp-guide
copilot plugin install halta@halta
```

`copilot plugin list` shows the installed plugin.

### Cursor

This repository is also a Cursor plugin (`.cursor-plugin/plugin.json`). It adds the server from `.mcp.json`.

To add the server by hand, put this in `~/.cursor/mcp.json` (all projects) or `.cursor/mcp.json` (one project):

```json
{
  "mcpServers": {
    "halta": {
      "url": "https://mcp.halta.camp/public"
    }
  }
}
```

Open **Cursor Settings → MCP** and check that `halta` is on. In chat, use Agent mode.

### Windsurf, TRAE and other clients

Any client that supports remote MCP servers over Streamable HTTP takes the address `https://mcp.halta.camp/public`, with no headers. Clients that only start local programs can use the `mcp-remote` bridge: `npx mcp-remote https://mcp.halta.camp/public`.

### Developers (OpenAI API, Agent SDKs)

Point the client's remote-MCP option at `https://mcp.halta.camp/public`; no authorization is needed. Allow the tools by name, for example `nearby_places`, `geocode`, `weather_here`, `route`, `reverse_geocode` and `fuel_prices`.

## Prompting

Say where you are or where you are going, and what you need. Halta looks up the place first.

- "Where can I stay overnight with a motorhome in Kranjska Gora?"
- "Campsites near the lifts at Kronplatz, open in winter, with electricity."
- "How much fresh snow falls at the top of Nassfeld by Saturday, and will it freeze tonight?"
- "Where can I empty the toilet cassette near Bled?" and "Where is the nearest public toilet in Bled?"
- "How long is the drive from Ljubljana to Cortina d'Ampezzo for a 3.5 t motorhome, 3.1 m high?"
- "Wo kann ich in Zell am See mit dem Wohnmobil übernachten?" (any language works)

Give the height, width, length and weight of your motorhome for routes. If you do not, the assistant should say which values it assumed.

## Tools

<!-- tools:start -->

| Tool | What it does | Inputs |
| --- | --- | --- |
| `fuel_prices` | Whether Slovenia has official prices for petrol 95 and diesel, in EUR per litre. | `country`?, `lat`?, `lon`? |
| `geocode` | Turns a place name or address in Europe into coordinates, best match first. | `country`?, `limit`?, `query` |
| `nearby_places` | Finds places a motorhome needs near a point in Europe, nearest first: campsites, motorhome stopovers, dump stations, drinking water, fuel, LPG, public toilets, ski areas and ski lifts. | `byRoad`?, `lat`, `limit`?, `lon`, `nearLifts`?, `radiusKm`?, `type` |
| `reverse_geocode` | Turns coordinates into a place name and address: road, village or town, county and country. | `lat`, `lon` |
| `route` | Road distance and estimated driving time between two points for a car, motorhome, bicycle or on foot. | `fromLat`, `fromLon`, `heightM`?, `lengthM`?, `profile`?, `toLat`, `toLon`, `weightT`?, `widthM`? |
| `weather_here` | Current weather and a 1–7 day forecast at a point: temperature, precipitation, wind gusts, frost, fresh snow per day, snow depth and freezing level. | `days`?, `elevationM`?, `lat`, `lon`, `skiAreaTop`? |

`?` marks an optional input. The full descriptions and input rules are in [tools.json](tools.json).

<!-- tools:end -->

## Rules for your agent

Paste this into `CLAUDE.md`, `AGENTS.md`, `GEMINI.md` or your Cursor rules. The Claude Code and Gemini plugins already include it.

```
# Halta

- Use the Halta tools for facts about places, weather, snow and routes for motorhomes in Europe. Do not answer these from memory.
- If the user names a place, call geocode first and use the best match; then call nearby_places, weather_here or route with its lat/lon.
- nearby_places type: campsite, motorhome_stop (Stellplatz, aire, area di sosta), dump_station (empty the cassette or grey water), water, fuel, lpg, toilets (a public toilet or WC for people, not the cassette), ski_area, ski_lift. Start with radiusKm 10 and widen to 25 or 50 if nothing is found, and say so.
- Near the lifts of a ski area: nearLifts=true (campsite or motorhome_stop) at the ski area's coordinates. Snow at a ski area: weather_here with skiAreaTop=true.
- Distances from nearby_places are straight-line: write "about X km (straight line)". Say whether fee, electricity and opening hours are known; if a detail is missing, say it is not mapped.
- route: use profile motorhome with the dimensions the user gave; ask for height, width, length and weight first, or say which dimensions you assumed. Give estimates, list toll sections and link the official pages. Never state toll, vignette or tunnel prices.
- fuel_prices: Slovenia's weekly price caps ended on 15 December 2026; the tool says whether official prices exist. Do not quote fuel prices from memory.
- Show the attribution text from the tool result as the source line (© OpenStreetMap contributors). Coverage is Europe only. Answer in the user's language.
```

## Troubleshooting

| Problem | What to do |
| --- | --- |
| Connection fails in Claude Code | Add the server with `--transport http`; without it Claude Code tries a local (stdio) server. |
| "Halta has reached today's shared limit" | The public address has a shared daily limit. Try again tomorrow, or ask at https://halta.camp/chat/. |
| No places found | Widen the radius (25 or 50 km). Coverage is Europe; a point outside Europe returns nothing. |
| A place name is not found | `geocode` takes a name or address; try the local spelling or add a country code. `nearby_places` takes coordinates, not names. |
| Opening hours or electricity missing | Not every place has them mapped in OpenStreetMap. The assistant should say "not mapped". |
| A route does not fit your motorhome | Give height, width, length and weight. The route is an estimate: always check the signs on the road. |
| Toll prices | Not included. The route lists the toll sections and links the official pages. |

Questions or problems: hello@halta.camp, or open an issue in this repository.

## Maintaining this repository

- `tools.json` and the Tools section above come from the live server. Run `python scripts/update-tools.py` when the tools change (it needs only Python 3).
- Bump `version` in `.claude-plugin/plugin.json`, `.cursor-plugin/plugin.json`, `.github/plugin/plugin.json` and `gemini-extension.json` whenever a plugin or the extension changes, so every client picks up the update. The Claude Code, Cursor and Copilot plugins share `.mcp.json`; Copilot CLI also uses `.claude-plugin/marketplace.json` as its marketplace.
- `GEMINI.md` and `skills/halta-motorhome-answers/SKILL.md` are the rules in [Rules for your agent](#rules-for-your-agent) in two shapes; keep the three in sync.
- Check the plugin with `claude plugin validate .` and the marketplace with `claude plugin validate .claude-plugin/marketplace.json`.
- Nothing secret belongs here: only the public address and public texts.

## Links

- [Halta Camp in Claude's directory](https://claude.ai/directory/halta-camp) · [in ChatGPT's directory](https://chatgpt.com/plugins/plugin_asdk_app_6b1c2f0cefd48191807fbe05de256f6e)
- [Halta](https://halta.camp) · [Ask Halta](https://halta.camp/chat/) · [For developers](https://halta.camp/developers/)
- [Privacy](https://halta.camp/privacy/) · [Terms](https://halta.camp/terms/) · [Legal notice](https://halta.camp/legal/)
- [MCP Registry entry](https://registry.modelcontextprotocol.io/v0/servers?search=camp.halta): `camp.halta/mcp`
- [Where the data comes from](https://halta.camp/about-the-data/)
