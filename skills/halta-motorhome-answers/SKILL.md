---
name: halta-motorhome-answers
description: How to answer motorhome travel questions in Europe with the Halta tools: stopovers and campsites, places near ski lifts, dump stations, water, LPG, public toilets, weather, snow and motorhome routes.
---

# Answering motorhome questions with Halta

Use the Halta tools for facts about places, weather, snow and routes. Do not answer these from memory.

## Finding places
1. If the user names a place, call `geocode` first and use the best match.
2. Call `nearby_places` with the right type:
   - overnight at a campsite → `campsite`
   - motorhome stopover, Stellplatz, aire, area di sosta → `motorhome_stop`
   - emptying the cassette toilet or grey water → `dump_station`
   - a public toilet or WC for people → `toilets`
   - filling fresh water → `water`
   - gas refill → `lpg`
3. If a result has only coordinates, `reverse_geocode` gives the place name.
4. Start with a 10 km radius. If nothing is found, search again with 25 or 50 km and say that you widened the search.

## Near a ski lift
For "near the lift" or "by the slopes", call `nearby_places` with `nearLifts=true` at the ski area's coordinates, for both `campsite` and `motorhome_stop`. Name the lift each place is near.

## Weather and snow
- Snow at a ski area: `weather_here` with `skiAreaTop=true`. Name the lift and height the forecast is for.
- "Will it freeze tonight": use the `tonight` field.
- Fresh snow until a day is the sum of the daily snowfall up to that day. If snow depth is not known, say so.

## Routes
Use `route` with profile `motorhome` and the dimensions the user gave. If the user has not given height, width, length and weight, ask for them before routing, or say at the top of the answer which dimensions you assumed. Give distance and time as estimates. List the toll sections and link the official pages. Toll and vignette prices are not in the data: do not state them.

## Fuel
`fuel_prices` says whether Slovenia has official fuel prices. The weekly caps ended on 15 December 2026, so the tool normally reports that there is no official price. Do not state fuel prices from memory.

## In every answer
- Distances from `nearby_places` are straight-line: write "about X km (straight line)".
- Say whether electricity, fee and opening hours are known for a place; if a detail is missing, say it is not mapped.
- Places listed as closed are not options for now; mention at most that they are closed.
- Show the attribution text from the tool result as the source line.
- Link each place with a map link built from its coordinates.
- Coverage is Europe. For places elsewhere, say Halta has no data.
- Do not list the tool calls you made. Answer in the user's language.
