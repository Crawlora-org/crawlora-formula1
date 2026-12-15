# Crawlora Formula 1 Rust SDK Operations

Generated from `openapi/public.json`. Deprecated, admin, and internal operations are excluded from this SDK contract.

Total operations: `34`

| Group | SDK method | Operation ID | HTTP | Params | Auth | Response | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- |
| formula1 | `formula1.driver` | `formula1-driver` | `GET /formula1/driver` | `driver_slug` (query String required) | `ApiKeyAuth` | `Formula1DriverResponse` |  |
| formula1 | `formula1.driver_grid` | `formula1-driver-grid` | `GET /formula1/driver-grid` | none | `ApiKeyAuth` | `Formula1DriverGridResponse` |  |
| formula1 | `formula1.driver_season_results` | `formula1-driver-season-results` | `GET /formula1/driver-season-results` | `driver_code` (query String required)<br>`season` (query i64)<br>`driver_slug` (query String) | `ApiKeyAuth` | `Formula1DriverSeasonResultsResponse` |  |
| formula1 | `formula1.driver_standings` | `formula1-driver-standings` | `GET /formula1/driver-standings` | `season` (query i64) | `ApiKeyAuth` | `Formula1DriverStandingsResponse` |  |
| formula1 | `formula1.fantasy_circuits` | `formula1-fantasy-circuits` | `GET /formula1/fantasy/circuits` | none | `ApiKeyAuth` | `Formula1FantasyCircuitsResponse` |  |
| formula1 | `formula1.fantasy_player_stats` | `formula1-fantasy-player-stats` | `GET /formula1/fantasy/player-stats` | `player_id` (query i64 required) | `ApiKeyAuth` | `Formula1FantasyPlayerStatsResponse` |  |
| formula1 | `formula1.fantasy_players` | `formula1-fantasy-players` | `GET /formula1/fantasy/players` | `gameday_id` (query i64 required) | `ApiKeyAuth` | `Formula1FantasyPlayersResponse` |  |
| formula1 | `formula1.fantasy_reference` | `formula1-fantasy-reference` | `GET /formula1/fantasy/reference` | `resource` (query String enum{boosters, constraints, countries, live-state, web-config, web-config-bundle, cloudinary, menu-items, partners, eos-config, mini-leagues} required) | `ApiKeyAuth` | `Formula1FantasyReferenceResponse` |  |
| formula1 | `formula1.fantasy_schedule` | `formula1-fantasy-schedule` | `GET /formula1/fantasy/schedule` | `view` (query String enum{sessions, combined}) | `ApiKeyAuth` | `Formula1FantasyScheduleResponse` |  |
| formula1 | `formula1.fantasy_translations` | `formula1-fantasy-translations` | `GET /formula1/fantasy/translations` | `language` (query String enum{en, de, es, fr, it, nl, pt-br}) | `ApiKeyAuth` | `Formula1FantasyTranslationsResponse` |  |
| formula1 | `formula1.filters` | `formula1-filters` | `GET /formula1/filters` | none | `ApiKeyAuth` | `Formula1FiltersResponse` |  |
| formula1 | `formula1.json_awards` | `formula1-json-awards` | `GET /formula1/json/awards` | `season` (query i64 required) | `ApiKeyAuth` | `Formula1JsonAwardsResponse` |  |
| formula1 | `formula1.json_constructors` | `formula1-json-constructors` | `GET /formula1/json/constructors` | `season` (query i64 required) | `ApiKeyAuth` | `Formula1JsonConstructorsResponse` |  |
| formula1 | `formula1.json_driver_assembly` | `formula1-json-driver-assembly` | `GET /formula1/json/driver-assembly` | `reference` (query String)<br>`identifier` (query String) | `ApiKeyAuth` | `Formula1JsonDriverAssemblyResponse` |  |
| formula1 | `formula1.json_drivers` | `formula1-json-drivers` | `GET /formula1/json/drivers` | `season` (query i64 required) | `ApiKeyAuth` | `Formula1JsonDriversResponse` |  |
| formula1 | `formula1.json_editorial` | `formula1-json-editorial` | `GET /formula1/json/editorial` | `resource` (query String enum{events, driver-listing, constructor-listing, race-calendar, results-archive} required)<br>`season` (query i64) | `ApiKeyAuth` | `Formula1JsonEditorialResponse` |  |
| formula1 | `formula1.json_event_tracker` | `formula1-json-event-tracker` | `GET /formula1/json/event-tracker` | none | `ApiKeyAuth` | `Formula1JsonEventTrackerResponse` |  |
| formula1 | `formula1.json_meeting_datasets` | `formula1-json-meeting-datasets` | `GET /formula1/json/meeting-datasets` | `season` (query i64 required)<br>`meeting` (query i64 required) | `ApiKeyAuth` | `Formula1JsonMeetingDatasetsResponse` |  |
| formula1 | `formula1.json_meetings` | `formula1-json-meetings` | `GET /formula1/json/meetings` | `season` (query i64 required) | `ApiKeyAuth` | `Formula1JsonMeetingsResponse` |  |
| formula1 | `formula1.json_race_assembly` | `formula1-json-race-assembly` | `GET /formula1/json/race-assembly` | `meeting` (query i64)<br>`season` (query i64)<br>`identifier` (query String) | `ApiKeyAuth` | `Formula1JsonRaceAssemblyResponse` |  |
| formula1 | `formula1.json_results` | `formula1-json-results` | `GET /formula1/json/results` | `meeting` (query i64 required)<br>`dataset` (query String enum{race, qualifying, starting-grid, pitstops, fastestlaps, sprint, sprint-grid, sprint-shootout, practice} required)<br>`session` (query i64) | `ApiKeyAuth` | `Formula1JsonResultsResponse` |  |
| formula1 | `formula1.json_season_award` | `formula1-json-season-award` | `GET /formula1/json/season-award` | `season` (query i64 required)<br>`award` (query String enum{fastest-laps, pole-positions, fastest-pit-stops, driver-of-the-day} required) | `ApiKeyAuth` | `Formula1JsonSeasonAwardResponse` |  |
| formula1 | `formula1.json_team_assembly` | `formula1-json-team-assembly` | `GET /formula1/json/team-assembly` | `key` (query String)<br>`identifier` (query String) | `ApiKeyAuth` | `Formula1JsonTeamAssemblyResponse` |  |
| formula1 | `formula1.meetings` | `formula1-meetings` | `GET /formula1/meetings` | `season` (query i64) | `ApiKeyAuth` | `Formula1MeetingsResponse` |  |
| formula1 | `formula1.race_calendar` | `formula1-race-calendar` | `GET /formula1/race-calendar` | `season` (query i64) | `ApiKeyAuth` | `Formula1RaceCalendarResponse` |  |
| formula1 | `formula1.race_hub` | `formula1-race-hub` | `GET /formula1/race-hub` | `event_slug` (query String required)<br>`season` (query i64) | `ApiKeyAuth` | `Formula1RaceHubResponse` |  |
| formula1 | `formula1.season_awards` | `formula1-season-awards` | `GET /formula1/season-awards` | `season` (query i64)<br>`award` (query String enum{fastest-laps, pole-positions, fastest-pit-stops, driver-of-the-day} required) | `ApiKeyAuth` | `Formula1SeasonAwardsResponse` |  |
| formula1 | `formula1.season_results` | `formula1-season-results` | `GET /formula1/season-results` | `season` (query i64) | `ApiKeyAuth` | `Formula1SeasonResultsResponse` |  |
| formula1 | `formula1.seasons` | `formula1-seasons` | `GET /formula1/seasons` | none | `ApiKeyAuth` | `Formula1SeasonsResponse` |  |
| formula1 | `formula1.session_results` | `formula1-session-results` | `GET /formula1/session-results` | `meeting_id` (query i64 required)<br>`session` (query String enum{race-result, qualifying, starting-grid, practice-1, practice-2, practice-3, pit-stop-summary, fastest-laps, sprint-results, sprint-grid, sprint-qualifying} required)<br>`season` (query i64)<br>`meeting_slug` (query String) | `ApiKeyAuth` | `Formula1SessionResultsResponse` |  |
| formula1 | `formula1.team` | `formula1-team` | `GET /formula1/team` | `team_slug` (query String required) | `ApiKeyAuth` | `Formula1TeamResponse` |  |
| formula1 | `formula1.team_grid` | `formula1-team-grid` | `GET /formula1/team-grid` | none | `ApiKeyAuth` | `Formula1TeamGridResponse` |  |
| formula1 | `formula1.team_season_results` | `formula1-team-season-results` | `GET /formula1/team-season-results` | `team` (query String required)<br>`season` (query i64) | `ApiKeyAuth` | `Formula1TeamSeasonResultsResponse` |  |
| formula1 | `formula1.team_standings` | `formula1-team-standings` | `GET /formula1/team-standings` | `season` (query i64) | `ApiKeyAuth` | `Formula1TeamStandingsResponse` |  |
