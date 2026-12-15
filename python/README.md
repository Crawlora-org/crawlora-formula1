# crawlora-formula1 — Formula 1 API client for Python

Python client for Crawlora's hosted Formula 1 API. It exposes 34 API endpoints covering race calendars, session results, driver and team standings, and fantasy data. Requests go to [Crawlora](https://crawlora.net/?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=formula1-python-homepage); the package does not run a browser or scrape
Formula 1 locally. A Crawlora account and `CRAWLORA_API_KEY` are required,
and API use is billed under your Crawlora account. Crawlora is independent from and not endorsed by
Formula 1 or its owners.

[Try in Playground](https://crawlora.net/playground?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=formula1-python-playground) · [Sign up](https://crawlora.net/signup?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=formula1-python-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=formula1-python-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=formula1-python-pricing)

## Install

```sh
python -m pip install crawlora-formula1
```

## Get an API key

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=formula1-python-signup), then open the [Crawlora console](https://crawlora.net/app?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=formula1-python-console) for API-key setup. Set your key in the shell before running the client:

```sh
export CRAWLORA_API_KEY="your-crawlora-api-key"
```

## Use

Save this example as `example.py`, then run `python example.py` after installing the package and setting your API key.

```python
import os

from crawlora_formula1 import Formula1Client

api_key = os.environ.get("CRAWLORA_API_KEY")
if not api_key:
    raise RuntimeError("Set CRAWLORA_API_KEY before running this example.")

with Formula1Client(api_key=api_key) as client:
    result_1 = client.race_calendar(season=2025)
    print(result_1)
    result_2 = client.driver_standings(season=2025)
    print(result_2)
```

The package also exports `Client` as an alias for `Formula1Client`. Operation
methods are available directly in snake_case and through the `formula1`
group. The async package client is `AsyncFormula1Client`; see the [online
endpoint and parameter reference](https://github.com/Crawlora-org/crawlora-formula1/blob/main/docs/usage.md) and [runnable example](https://github.com/Crawlora-org/crawlora-formula1/blob/main/examples/python.py).

### Async usage

The package also exports `AsyncClient` for asynchronous requests:

```python
import asyncio
import os

from crawlora_formula1 import AsyncClient

async def main():
    api_key = os.environ.get("CRAWLORA_API_KEY")
    if not api_key:
        raise RuntimeError("Set CRAWLORA_API_KEY before running this example.")
    async with AsyncClient(api_key=api_key) as client:
        result_1 = await client.race_calendar(season=2025)
        print(result_1)

asyncio.run(main())
```

See the [runnable example](https://github.com/Crawlora-org/crawlora-formula1/blob/main/examples/python.py) for a complete usage example.

## Supported Formula 1 API endpoints

This package exposes every route below through direct snake_case methods and the `formula1` group. See the [endpoint and parameter reference](https://github.com/Crawlora-org/crawlora-formula1/blob/main/docs/usage.md) for complete input details.

| Method | Endpoint | API operation | Description |
| --- | --- | --- | --- |
| `GET` | `/formula1/driver` | `formula1-driver` | One Formula 1 driver profile |
| `GET` | `/formula1/driver-grid` | `formula1-driver-grid` | The Formula 1 driver grid the site currently shows |
| `GET` | `/formula1/driver-season-results` | `formula1-driver-season-results` | One Formula 1 driver's race-by-race results for a season |
| `GET` | `/formula1/driver-standings` | `formula1-driver-standings` | Formula 1 drivers' championship standings |
| `GET` | `/formula1/fantasy/circuits` | `formula1-fantasy-circuits` | Formula 1 Fantasy circuit configurations |
| `GET` | `/formula1/fantasy/player-stats` | `formula1-fantasy-player-stats` | Formula 1 Fantasy statistics for one driver or constructor |
| `GET` | `/formula1/fantasy/players` | `formula1-fantasy-players` | Formula 1 Fantasy drivers and constructors for one gameday |
| `GET` | `/formula1/fantasy/reference` | `formula1-fantasy-reference` | Formula 1 Fantasy reference feeds |
| `GET` | `/formula1/fantasy/schedule` | `formula1-fantasy-schedule` | Formula 1 Fantasy race-weekend schedule |
| `GET` | `/formula1/fantasy/translations` | `formula1-fantasy-translations` | Formula 1 Fantasy UI translation map |
| `GET` | `/formula1/filters` | `formula1-filters` | List the pinned Formula 1 request values |
| `GET` | `/formula1/json/awards` | `formula1-json-awards` | Formula 1 season awards from the JSON API |
| `GET` | `/formula1/json/constructors` | `formula1-json-constructors` | Formula 1 constructors from the JSON API |
| `GET` | `/formula1/json/driver-assembly` | `formula1-json-driver-assembly` | One Formula 1 driver's editorial assembly |
| `GET` | `/formula1/json/drivers` | `formula1-json-drivers` | Formula 1 driver codes from the JSON API |
| `GET` | `/formula1/json/editorial` | `formula1-json-editorial` | Formula 1 editorial JSON resources |
| `GET` | `/formula1/json/event-tracker` | `formula1-json-event-tracker` | Formula 1 event tracker: current season context and live-timing source |
| `GET` | `/formula1/json/meeting-datasets` | `formula1-json-meeting-datasets` | Formula 1 session datasets for one meeting, from the JSON API |
| `GET` | `/formula1/json/meetings` | `formula1-json-meetings` | Formula 1 meeting ids from the JSON API |
| `GET` | `/formula1/json/race-assembly` | `formula1-json-race-assembly` | One Formula 1 race weekend's editorial assembly |
| `GET` | `/formula1/json/results` | `formula1-json-results` | One Formula 1 session dataset's rich JSON payload |
| `GET` | `/formula1/json/season-award` | `formula1-json-season-award` | One Formula 1 season award's rich JSON payload |
| `GET` | `/formula1/json/team-assembly` | `formula1-json-team-assembly` | One Formula 1 team's editorial assembly |
| `GET` | `/formula1/meetings` | `formula1-meetings` | Formula 1 meetings with numeric meeting ids for one season |
| `GET` | `/formula1/race-calendar` | `formula1-race-calendar` | Formula 1 race calendar for one season |
| `GET` | `/formula1/race-hub` | `formula1-race-hub` | One Formula 1 race weekend hub |
| `GET` | `/formula1/season-awards` | `formula1-season-awards` | Formula 1 season award winners by round |
| `GET` | `/formula1/season-results` | `formula1-season-results` | Formula 1 season results table |
| `GET` | `/formula1/seasons` | `formula1-seasons` | Formula 1 seasons published by the results archive |
| `GET` | `/formula1/session-results` | `formula1-session-results` | One Formula 1 session result table by meeting id |
| `GET` | `/formula1/team` | `formula1-team` | One Formula 1 team profile |
| `GET` | `/formula1/team-grid` | `formula1-team-grid` | The Formula 1 team grid the site currently shows |
| `GET` | `/formula1/team-season-results` | `formula1-team-season-results` | One Formula 1 team's race-by-race points for a season |
| `GET` | `/formula1/team-standings` | `formula1-team-standings` | Formula 1 constructors' championship standings |

## Configuration

Pass your key through `api_key` or read `CRAWLORA_API_KEY` from the environment.
Keep credentials out of source control and logs. Requests go to Crawlora's
hosted API.
