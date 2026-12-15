# Crawlora Formula 1 JavaScript Client Operations

Generated from `openapi/public.json`. Deprecated, admin, and internal operations are excluded from this SDK contract.

Total operations: `34`

| Group | SDK method | Operation ID | HTTP | Params | Auth | Response | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- |
| formula1 | `formula1.driver` | `formula1-driver` | `GET /formula1/driver` | `driver_slug` (query string required) | `ApiKeyAuth` | `Formula1DriverResponse` |  |
| formula1 | `formula1.driverGrid` | `formula1-driver-grid` | `GET /formula1/driver-grid` | none | `ApiKeyAuth` | `Formula1DriverGridResponse` |  |
| formula1 | `formula1.driverSeasonResults` | `formula1-driver-season-results` | `GET /formula1/driver-season-results` | `driver_code` (query string required)<br>`season` (query number)<br>`driver_slug` (query string) | `ApiKeyAuth` | `Formula1DriverSeasonResultsResponse` |  |
| formula1 | `formula1.driverStandings` | `formula1-driver-standings` | `GET /formula1/driver-standings` | `season` (query number) | `ApiKeyAuth` | `Formula1DriverStandingsResponse` |  |
| formula1 | `formula1.fantasyCircuits` | `formula1-fantasy-circuits` | `GET /formula1/fantasy/circuits` | none | `ApiKeyAuth` | `Formula1FantasyCircuitsResponse` |  |
| formula1 | `formula1.fantasyPlayerStats` | `formula1-fantasy-player-stats` | `GET /formula1/fantasy/player-stats` | `player_id` (query number required) | `ApiKeyAuth` | `Formula1FantasyPlayerStatsResponse` |  |
| formula1 | `formula1.fantasyPlayers` | `formula1-fantasy-players` | `GET /formula1/fantasy/players` | `gameday_id` (query number required) | `ApiKeyAuth` | `Formula1FantasyPlayersResponse` |  |
| formula1 | `formula1.fantasyReference` | `formula1-fantasy-reference` | `GET /formula1/fantasy/reference` | `resource` (query "boosters" \| "constraints" \| "countries" \| "live-state" \| "web-config" \| "web-config-bundle" \| "cloudinary" \| "menu-items" \| "partners" \| "eos-config" \| "mini-leagues" required) | `ApiKeyAuth` | `Formula1FantasyReferenceResponse` |  |
| formula1 | `formula1.fantasySchedule` | `formula1-fantasy-schedule` | `GET /formula1/fantasy/schedule` | `view` (query "sessions" \| "combined") | `ApiKeyAuth` | `Formula1FantasyScheduleResponse` |  |
| formula1 | `formula1.fantasyTranslations` | `formula1-fantasy-translations` | `GET /formula1/fantasy/translations` | `language` (query "en" \| "de" \| "es" \| "fr" \| "it" \| "nl" \| "pt-br") | `ApiKeyAuth` | `Formula1FantasyTranslationsResponse` |  |
| formula1 | `formula1.filters` | `formula1-filters` | `GET /formula1/filters` | none | `ApiKeyAuth` | `Formula1FiltersResponse` |  |
| formula1 | `formula1.jsonAwards` | `formula1-json-awards` | `GET /formula1/json/awards` | `season` (query number required) | `ApiKeyAuth` | `Formula1JsonAwardsResponse` |  |
| formula1 | `formula1.jsonConstructors` | `formula1-json-constructors` | `GET /formula1/json/constructors` | `season` (query number required) | `ApiKeyAuth` | `Formula1JsonConstructorsResponse` |  |
| formula1 | `formula1.jsonDriverAssembly` | `formula1-json-driver-assembly` | `GET /formula1/json/driver-assembly` | `reference` (query string)<br>`identifier` (query string) | `ApiKeyAuth` | `Formula1JsonDriverAssemblyResponse` |  |
| formula1 | `formula1.jsonDrivers` | `formula1-json-drivers` | `GET /formula1/json/drivers` | `season` (query number required) | `ApiKeyAuth` | `Formula1JsonDriversResponse` |  |
| formula1 | `formula1.jsonEditorial` | `formula1-json-editorial` | `GET /formula1/json/editorial` | `resource` (query "events" \| "driver-listing" \| "constructor-listing" \| "race-calendar" \| "results-archive" required)<br>`season` (query number) | `ApiKeyAuth` | `Formula1JsonEditorialResponse` |  |
| formula1 | `formula1.jsonEventTracker` | `formula1-json-event-tracker` | `GET /formula1/json/event-tracker` | none | `ApiKeyAuth` | `Formula1JsonEventTrackerResponse` |  |
| formula1 | `formula1.jsonMeetingDatasets` | `formula1-json-meeting-datasets` | `GET /formula1/json/meeting-datasets` | `season` (query number required)<br>`meeting` (query number required) | `ApiKeyAuth` | `Formula1JsonMeetingDatasetsResponse` |  |
| formula1 | `formula1.jsonMeetings` | `formula1-json-meetings` | `GET /formula1/json/meetings` | `season` (query number required) | `ApiKeyAuth` | `Formula1JsonMeetingsResponse` |  |
| formula1 | `formula1.jsonRaceAssembly` | `formula1-json-race-assembly` | `GET /formula1/json/race-assembly` | `meeting` (query number)<br>`season` (query number)<br>`identifier` (query string) | `ApiKeyAuth` | `Formula1JsonRaceAssemblyResponse` |  |
| formula1 | `formula1.jsonResults` | `formula1-json-results` | `GET /formula1/json/results` | `meeting` (query number required)<br>`dataset` (query "race" \| "qualifying" \| "starting-grid" \| "pitstops" \| "fastestlaps" \| "sprint" \| "sprint-grid" \| "sprint-shootout" \| "practice" required)<br>`session` (query number) | `ApiKeyAuth` | `Formula1JsonResultsResponse` |  |
| formula1 | `formula1.jsonSeasonAward` | `formula1-json-season-award` | `GET /formula1/json/season-award` | `season` (query number required)<br>`award` (query "fastest-laps" \| "pole-positions" \| "fastest-pit-stops" \| "driver-of-the-day" required) | `ApiKeyAuth` | `Formula1JsonSeasonAwardResponse` |  |
| formula1 | `formula1.jsonTeamAssembly` | `formula1-json-team-assembly` | `GET /formula1/json/team-assembly` | `key` (query string)<br>`identifier` (query string) | `ApiKeyAuth` | `Formula1JsonTeamAssemblyResponse` |  |
| formula1 | `formula1.meetings` | `formula1-meetings` | `GET /formula1/meetings` | `season` (query number) | `ApiKeyAuth` | `Formula1MeetingsResponse` |  |
| formula1 | `formula1.raceCalendar` | `formula1-race-calendar` | `GET /formula1/race-calendar` | `season` (query number) | `ApiKeyAuth` | `Formula1RaceCalendarResponse` |  |
| formula1 | `formula1.raceHub` | `formula1-race-hub` | `GET /formula1/race-hub` | `event_slug` (query string required)<br>`season` (query number) | `ApiKeyAuth` | `Formula1RaceHubResponse` |  |
| formula1 | `formula1.seasonAwards` | `formula1-season-awards` | `GET /formula1/season-awards` | `season` (query number)<br>`award` (query "fastest-laps" \| "pole-positions" \| "fastest-pit-stops" \| "driver-of-the-day" required) | `ApiKeyAuth` | `Formula1SeasonAwardsResponse` |  |
| formula1 | `formula1.seasonResults` | `formula1-season-results` | `GET /formula1/season-results` | `season` (query number) | `ApiKeyAuth` | `Formula1SeasonResultsResponse` |  |
| formula1 | `formula1.seasons` | `formula1-seasons` | `GET /formula1/seasons` | none | `ApiKeyAuth` | `Formula1SeasonsResponse` |  |
| formula1 | `formula1.sessionResults` | `formula1-session-results` | `GET /formula1/session-results` | `meeting_id` (query number required)<br>`session` (query "race-result" \| "qualifying" \| "starting-grid" \| "practice-1" \| "practice-2" \| "practice-3" \| "pit-stop-summary" \| "fastest-laps" \| "sprint-results" \| "sprint-grid" \| "sprint-qualifying" required)<br>`season` (query number)<br>`meeting_slug` (query string) | `ApiKeyAuth` | `Formula1SessionResultsResponse` |  |
| formula1 | `formula1.team` | `formula1-team` | `GET /formula1/team` | `team_slug` (query string required) | `ApiKeyAuth` | `Formula1TeamResponse` |  |
| formula1 | `formula1.teamGrid` | `formula1-team-grid` | `GET /formula1/team-grid` | none | `ApiKeyAuth` | `Formula1TeamGridResponse` |  |
| formula1 | `formula1.teamSeasonResults` | `formula1-team-season-results` | `GET /formula1/team-season-results` | `team` (query string required)<br>`season` (query number) | `ApiKeyAuth` | `Formula1TeamSeasonResultsResponse` |  |
| formula1 | `formula1.teamStandings` | `formula1-team-standings` | `GET /formula1/team-standings` | `season` (query number) | `ApiKeyAuth` | `Formula1TeamStandingsResponse` |  |
