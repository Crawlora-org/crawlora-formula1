# Crawlora Formula 1 API client for Ruby (`crawlora-formula1`)

This Ruby gem calls Crawlora's hosted Formula 1 API at `https://api.crawlora.net/api/v1`. It exposes 34 endpoints covering race calendars, session results, driver and team standings, and fantasy data; it does not call or scrape Formula 1 directly. Requests require your Crawlora API key and use your account's service plan.

[Try in Playground](https://crawlora.net/playground?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=formula1-ruby-playground) · [Sign up](https://crawlora.net/signup?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=formula1-ruby-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=formula1-ruby-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=formula1-ruby-pricing)

## Install

```ruby
gem "crawlora-formula1"
```

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=formula1-ruby-signup), open the [Crawlora console](https://crawlora.net/app?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=formula1-ruby-console) to get an API key, and set `CRAWLORA_API_KEY` before running the client:

```ruby
require "json"
require "crawlora/formula1"

client = Crawlora::Formula1::Client.new
result = client.request("formula1-race-calendar", JSON.parse("{\"season\": 2025}"))
puts result
client.close
```

Use an operation-specific method for normal calls. `request(operation_id, params = {}, response_type: :auto)` is available for every operation. `response_type: :text` returns raw response text. This gem includes 34 API operations.

```ruby
client = Crawlora::Formula1::Client.new(api_key: ENV.fetch("CRAWLORA_API_KEY"), timeout: 30)
# client.<operation_method>(<endpoint parameters>)
client.close
```

Client options include `api_key`, `base_url`, and `timeout`. Ruby stdlib provides the HTTP and JSON support.

## Supported Formula 1 API endpoints

Browse every route included in this gem. The [endpoint reference](https://github.com/Crawlora-org/crawlora-formula1/blob/main/docs/usage.md) includes parameter and response details.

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

See [Crawlora](https://crawlora.net/?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=formula1-ruby-homepage), the [API documentation](https://crawlora.net/docs?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=formula1-ruby-api-docs), and [the package repository](https://github.com/Crawlora-org/crawlora-formula1) for account setup, the API operation reference, and release history.
