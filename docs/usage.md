# Formula 1 API endpoint reference and client usage

This reference lists all 34 public Formula 1 API endpoints exposed by the JavaScript/TypeScript, Python, Go, Ruby, Java, PHP, and Rust clients, including the `@crawlora-org/formula1`, `crawlora-formula1`, and `crawlora-formula1` packages. The clients call Crawlora's hosted API. Set `CRAWLORA_API_KEY` to a key for your Crawlora account before making requests. Service usage is billed under that account. These clients do not run a browser or scrape Formula 1 locally; Crawlora is independent from and not endorsed by Formula 1 or its owners.

The package tracks the public API contract revision `sha256:f7b7659bb51614dce289ac3497a0ef5f093c93fcf55f88e3d0df531874fb362a` bundled with release `0.1.0`. Maintainers can preview daily contract updates with the repository's `Sync live API contract` workflow; unchanged contracts do not produce package releases.

All language packages expose the selected public API operations in the bundled contract. JavaScript uses camelCase methods, Python and Rust use snake_case methods. JavaScript, Python, and Rust methods are grouped under `formula1`; Rust uses typed parameter structs and returns the complete HTTP response.

## Examples

The checked-in examples discover current entities or feeds before making the related requests, using parameter names and values supported by the API contract:

- [JavaScript](../examples/javascript.mjs)
- [Python](../examples/python.py)
- [Rust](../rust/examples/quick_start.rs)



## Complete operation reference

Required and optional parameter names below come from this package's generated OpenAPI contract. Path parameters are passed alongside query and body values in the same method argument object/keywords.

| JavaScript | Python | Rust | Endpoint | Parameters | Description |
| --- | --- | --- | --- | --- | --- |
| `driver` | `driver` | `formula1.driver` | `GET /formula1/driver` | `driver_slug` (query, required) | One Formula 1 driver profile |
| `driverGrid` | `driver_grid` | `formula1.driver_grid` | `GET /formula1/driver-grid` | — | The Formula 1 driver grid the site currently shows |
| `driverSeasonResults` | `driver_season_results` | `formula1.driver_season_results` | `GET /formula1/driver-season-results` | `driver_code` (query, required), `season` (query, optional), `driver_slug` (query, optional) | One Formula 1 driver's race-by-race results for a season |
| `driverStandings` | `driver_standings` | `formula1.driver_standings` | `GET /formula1/driver-standings` | `season` (query, optional) | Formula 1 drivers' championship standings |
| `fantasyCircuits` | `fantasy_circuits` | `formula1.fantasy_circuits` | `GET /formula1/fantasy/circuits` | — | Formula 1 Fantasy circuit configurations |
| `fantasyPlayers` | `fantasy_players` | `formula1.fantasy_players` | `GET /formula1/fantasy/players` | `gameday_id` (query, required) | Formula 1 Fantasy drivers and constructors for one gameday |
| `fantasyPlayerStats` | `fantasy_player_stats` | `formula1.fantasy_player_stats` | `GET /formula1/fantasy/player-stats` | `player_id` (query, required) | Formula 1 Fantasy statistics for one driver or constructor |
| `fantasyReference` | `fantasy_reference` | `formula1.fantasy_reference` | `GET /formula1/fantasy/reference` | `resource` (query, required; values: `boosters`, `constraints`, `countries`, `live-state`, `web-config`, `web-config-bundle`, `cloudinary`, `menu-items`, `partners`, `eos-config`, `mini-leagues`) | Formula 1 Fantasy reference feeds |
| `fantasySchedule` | `fantasy_schedule` | `formula1.fantasy_schedule` | `GET /formula1/fantasy/schedule` | `view` (query, optional; values: `sessions`, `combined`) | Formula 1 Fantasy race-weekend schedule |
| `fantasyTranslations` | `fantasy_translations` | `formula1.fantasy_translations` | `GET /formula1/fantasy/translations` | `language` (query, optional; values: `en`, `de`, `es`, `fr`, `it`, `nl`, `pt-br`) | Formula 1 Fantasy UI translation map |
| `filters` | `filters` | `formula1.filters` | `GET /formula1/filters` | — | List the pinned Formula 1 request values |
| `jsonAwards` | `json_awards` | `formula1.json_awards` | `GET /formula1/json/awards` | `season` (query, required) | Formula 1 season awards from the JSON API |
| `jsonConstructors` | `json_constructors` | `formula1.json_constructors` | `GET /formula1/json/constructors` | `season` (query, required) | Formula 1 constructors from the JSON API |
| `jsonDriverAssembly` | `json_driver_assembly` | `formula1.json_driver_assembly` | `GET /formula1/json/driver-assembly` | `reference` (query, optional), `identifier` (query, optional) | One Formula 1 driver's editorial assembly |
| `jsonDrivers` | `json_drivers` | `formula1.json_drivers` | `GET /formula1/json/drivers` | `season` (query, required) | Formula 1 driver codes from the JSON API |
| `jsonEditorial` | `json_editorial` | `formula1.json_editorial` | `GET /formula1/json/editorial` | `resource` (query, required; values: `events`, `driver-listing`, `constructor-listing`, `race-calendar`, `results-archive`), `season` (query, optional) | Formula 1 editorial JSON resources |
| `jsonEventTracker` | `json_event_tracker` | `formula1.json_event_tracker` | `GET /formula1/json/event-tracker` | — | Formula 1 event tracker: current season context and live-timing source |
| `jsonMeetingDatasets` | `json_meeting_datasets` | `formula1.json_meeting_datasets` | `GET /formula1/json/meeting-datasets` | `season` (query, required), `meeting` (query, required) | Formula 1 session datasets for one meeting, from the JSON API |
| `jsonMeetings` | `json_meetings` | `formula1.json_meetings` | `GET /formula1/json/meetings` | `season` (query, required) | Formula 1 meeting ids from the JSON API |
| `jsonRaceAssembly` | `json_race_assembly` | `formula1.json_race_assembly` | `GET /formula1/json/race-assembly` | `meeting` (query, optional), `season` (query, optional), `identifier` (query, optional) | One Formula 1 race weekend's editorial assembly |
| `jsonResults` | `json_results` | `formula1.json_results` | `GET /formula1/json/results` | `meeting` (query, required), `dataset` (query, required; values: `race`, `qualifying`, `starting-grid`, `pitstops`, `fastestlaps`, `sprint`, `sprint-grid`, `sprint-shootout`, `practice`), `session` (query, optional) | One Formula 1 session dataset's rich JSON payload |
| `jsonSeasonAward` | `json_season_award` | `formula1.json_season_award` | `GET /formula1/json/season-award` | `season` (query, required), `award` (query, required; values: `fastest-laps`, `pole-positions`, `fastest-pit-stops`, `driver-of-the-day`) | One Formula 1 season award's rich JSON payload |
| `jsonTeamAssembly` | `json_team_assembly` | `formula1.json_team_assembly` | `GET /formula1/json/team-assembly` | `key` (query, optional), `identifier` (query, optional) | One Formula 1 team's editorial assembly |
| `meetings` | `meetings` | `formula1.meetings` | `GET /formula1/meetings` | `season` (query, optional) | Formula 1 meetings with numeric meeting ids for one season |
| `raceCalendar` | `race_calendar` | `formula1.race_calendar` | `GET /formula1/race-calendar` | `season` (query, optional) | Formula 1 race calendar for one season |
| `raceHub` | `race_hub` | `formula1.race_hub` | `GET /formula1/race-hub` | `event_slug` (query, required), `season` (query, optional) | One Formula 1 race weekend hub |
| `seasonAwards` | `season_awards` | `formula1.season_awards` | `GET /formula1/season-awards` | `season` (query, optional), `award` (query, required; values: `fastest-laps`, `pole-positions`, `fastest-pit-stops`, `driver-of-the-day`) | Formula 1 season award winners by round |
| `seasonResults` | `season_results` | `formula1.season_results` | `GET /formula1/season-results` | `season` (query, optional) | Formula 1 season results table |
| `seasons` | `seasons` | `formula1.seasons` | `GET /formula1/seasons` | — | Formula 1 seasons published by the results archive |
| `sessionResults` | `session_results` | `formula1.session_results` | `GET /formula1/session-results` | `meeting_id` (query, required), `session` (query, required; values: `race-result`, `qualifying`, `starting-grid`, `practice-1`, `practice-2`, `practice-3`, `pit-stop-summary`, `fastest-laps`, `sprint-results`, `sprint-grid`, `sprint-qualifying`), `season` (query, optional), `meeting_slug` (query, optional) | One Formula 1 session result table by meeting id |
| `team` | `team` | `formula1.team` | `GET /formula1/team` | `team_slug` (query, required) | One Formula 1 team profile |
| `teamGrid` | `team_grid` | `formula1.team_grid` | `GET /formula1/team-grid` | — | The Formula 1 team grid the site currently shows |
| `teamSeasonResults` | `team_season_results` | `formula1.team_season_results` | `GET /formula1/team-season-results` | `team` (query, required), `season` (query, optional) | One Formula 1 team's race-by-race points for a season |
| `teamStandings` | `team_standings` | `formula1.team_standings` | `GET /formula1/team-standings` | `season` (query, optional) | Formula 1 constructors' championship standings |

## Client forms

- JavaScript: import `Formula1Client` (also exported as `Client`) from `@crawlora-org/formula1`; use `new Formula1Client({ apiKey })` and `await client.method({ ... })`.
- Python: import `Formula1Client` (also exported as `Client`) from `crawlora_formula1`; use `with Formula1Client(api_key=...) as client` and `client.method(...)`.
- Python async class: `AsyncFormula1Client`, used with `async with` and `await`.
- Rust: add `crawlora-formula1` with Cargo; import `Client` and the generated operation parameter struct, then call `client.formula1.<snake_case_method>(params).await`. See the [Rust example](https://github.com/Crawlora-org/crawlora-formula1/blob/main/rust/examples/quick_start.rs).

See the package READMEs for installation details. Keep API keys in environment variables or a secret store; do not commit them.
