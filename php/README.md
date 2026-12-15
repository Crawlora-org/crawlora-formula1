# Crawlora Formula 1 API client for PHP (`crawlora/formula1`)

This PHP package calls Crawlora's hosted Formula 1 API at `https://api.crawlora.net/api/v1`. It exposes 34 endpoints covering race calendars, session results, driver and team standings, and fantasy data. It does not call or scrape Formula 1 directly. Requests require a Crawlora API key and use your Crawlora account's service plan.

[Try in Playground](https://crawlora.net/playground?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=formula1-php-playground) · [Sign up](https://crawlora.net/signup?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=formula1-php-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=formula1-php-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=formula1-php-pricing)

## Install

```sh
composer require crawlora/formula1
```

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=formula1-php-signup), open the [Crawlora console](https://crawlora.net/app?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=formula1-php-console) to get an API key, then set `CRAWLORA_API_KEY` in your environment.

```php
<?php
require __DIR__ . '/vendor/autoload.php';

$client = new Crawlora\Formula1\Client(apiKey: getenv('CRAWLORA_API_KEY'));
$result = $client->request("formula1-race-calendar", ['season' => 2025]);
print_r($result);
$client->close();
```

The client uses PHP cURL and JSON. Constructor options are `apiKey`, `baseUrl`, and `timeout`. Call the operation-specific method for direct access to each supported operation, or `request($operationId, $params, $responseType)` to dispatch by operation ID. Set `$responseType` to `text` for raw text output such as transcript formats. The package includes 34 API operations.

## Supported Formula 1 API endpoints

Browse every route included in this Composer package. The [endpoint reference](https://github.com/Crawlora-org/crawlora-formula1/blob/main/docs/usage.md) includes parameter and response details.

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

See [Crawlora](https://crawlora.net/?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=formula1-php-homepage), the [API documentation](https://crawlora.net/docs?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=formula1-php-api-docs), and the [PHP client source](https://github.com/Crawlora-org/crawlora-formula1). The complete operation and parameter reference is in the [platform repository](https://github.com/Crawlora-org/crawlora-formula1/blob/main/docs/usage.md).
