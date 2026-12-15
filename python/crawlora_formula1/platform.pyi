from __future__ import annotations

import sys
from typing import Any, Callable, Iterable, Iterator, Literal, Mapping, overload

if sys.version_info >= (3, 11):
    from typing import NotRequired, Required, TypedDict, Unpack
else:
    from typing_extensions import NotRequired, Required, TypedDict, Unpack

ResponseType = Literal["auto", "json", "text", "stream"]

class CrawloraError(Exception):
    status: int
    code: int | None
    body: Any
    raw_body: str
    headers: Mapping[str, str]
    request_id: str | None
    def __init__(self, message: str, *, status: int = ..., code: int | None = ..., body: Any = ..., raw_body: str = ..., headers: Mapping[str, str] | None = ..., request_id: str | None = ..., cause: BaseException | None = ...) -> None: ...

class CrawloraClientError(CrawloraError): ...
class CrawloraServerError(CrawloraError): ...
class CrawloraNetworkError(CrawloraError): ...

class _RequestOptions(TypedDict, total=False):
    _response_type: ResponseType
    _timeout: float
    _headers: Mapping[str, str]

ModelAppResponse = TypedDict('ModelAppResponse', {
    'code': NotRequired[int],
    'data': NotRequired[Any],
    'msg': NotRequired[Any],
}, total=False)

ModelFormula1TeamStandingsResponse = TypedDict('ModelFormula1TeamStandingsResponse', {
    'available': NotRequired[bool],
    'count': NotRequired[int],
    'fetched_at': NotRequired[str],
    'season': NotRequired[int],
    'source_url': NotRequired[str],
    'standings': NotRequired[list[ModelFormula1TeamStanding]],
}, total=False)

ModelFormula1TeamStanding = TypedDict('ModelFormula1TeamStanding', {
    'points': NotRequired[float],
    'position': NotRequired[int],
    'team': NotRequired[str],
    'team_slug': NotRequired[str],
    'team_url': NotRequired[str],
}, total=False)

ModelFormula1TeamSeasonResultsResponse = TypedDict('ModelFormula1TeamSeasonResultsResponse', {
    'count': NotRequired[int],
    'fetched_at': NotRequired[str],
    'rounds': NotRequired[list[ModelFormula1TeamSeasonRound]],
    'season': NotRequired[int],
    'source_url': NotRequired[str],
    'team': NotRequired[str],
    'team_slug': NotRequired[str],
}, total=False)

ModelFormula1TeamSeasonRound = TypedDict('ModelFormula1TeamSeasonRound', {
    'date': NotRequired[str],
    'grand_prix': NotRequired[str],
    'points': NotRequired[float],
    'round': NotRequired[int],
}, total=False)

ModelFormula1TeamGridResponse = TypedDict('ModelFormula1TeamGridResponse', {
    'count': NotRequired[int],
    'fetched_at': NotRequired[str],
    'season': NotRequired[int],
    'source_url': NotRequired[str],
    'teams': NotRequired[list[ModelFormula1GridTeam]],
}, total=False)

ModelFormula1GridTeam = TypedDict('ModelFormula1GridTeam', {
    'colour': NotRequired[str],
    'drivers': NotRequired[list[ModelFormula1GridTeamDriver]],
    'name': NotRequired[str],
    'slug': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelFormula1GridTeamDriver = TypedDict('ModelFormula1GridTeamDriver', {
    'first_name': NotRequired[str],
    'full_name': NotRequired[str],
    'last_name': NotRequired[str],
}, total=False)

ModelFormula1TeamResponse = TypedDict('ModelFormula1TeamResponse', {
    'count': NotRequired[int],
    'fetched_at': NotRequired[str],
    'source_url': NotRequired[str],
    'team': NotRequired[ModelFormula1TeamInfo],
}, total=False)

ModelFormula1TeamInfo = TypedDict('ModelFormula1TeamInfo', {
    'career_stats': NotRequired[list[ModelFormula1Stat]],
    'drivers': NotRequired[list[ModelFormula1DriverLink]],
    'name': NotRequired[str],
    'season': NotRequired[int],
    'season_stats': NotRequired[list[ModelFormula1Stat]],
    'slug': NotRequired[str],
    'team_stats': NotRequired[list[ModelFormula1Stat]],
}, total=False)

ModelFormula1Stat = TypedDict('ModelFormula1Stat', {
    'name': NotRequired[str],
    'value': NotRequired[str],
}, total=False)

ModelFormula1DriverLink = TypedDict('ModelFormula1DriverLink', {
    'name': NotRequired[str],
    'slug': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelFormula1SessionResultsResponse = TypedDict('ModelFormula1SessionResultsResponse', {
    'circuit': NotRequired[str],
    'count': NotRequired[int],
    'date_text': NotRequired[str],
    'fetched_at': NotRequired[str],
    'grand_prix': NotRequired[str],
    'meeting_id': NotRequired[int],
    'results': NotRequired[list[ModelFormula1SessionResult]],
    'season': NotRequired[int],
    'session': NotRequired[str],
    'session_label': NotRequired[str],
    'source_url': NotRequired[str],
}, total=False)

ModelFormula1SessionResult = TypedDict('ModelFormula1SessionResult', {
    'avg_speed': NotRequired[float],
    'driver': NotRequired[str],
    'driver_tla': NotRequired[str],
    'gap': NotRequired[str],
    'lap': NotRequired[int],
    'laps': NotRequired[int],
    'number': NotRequired[int],
    'points': NotRequired[float],
    'position': NotRequired[int],
    'position_text': NotRequired[str],
    'q1': NotRequired[str],
    'q2': NotRequired[str],
    'q3': NotRequired[str],
    'stop_time': NotRequired[str],
    'stops': NotRequired[int],
    'team': NotRequired[str],
    'time': NotRequired[str],
    'time_of_day': NotRequired[str],
    'total_time': NotRequired[str],
}, total=False)

ModelFormula1SeasonsResponse = TypedDict('ModelFormula1SeasonsResponse', {
    'count': NotRequired[int],
    'current_season': NotRequired[int],
    'fetched_at': NotRequired[str],
    'seasons': NotRequired[list[ModelFormula1Season]],
    'source_url': NotRequired[str],
}, total=False)

ModelFormula1Season = TypedDict('ModelFormula1Season', {
    'current': NotRequired[bool],
    'season': NotRequired[int],
    'url': NotRequired[str],
}, total=False)

ModelFormula1SeasonResultsResponse = TypedDict('ModelFormula1SeasonResultsResponse', {
    'count': NotRequired[int],
    'fetched_at': NotRequired[str],
    'results': NotRequired[list[ModelFormula1SeasonResult]],
    'season': NotRequired[int],
    'source_url': NotRequired[str],
}, total=False)

ModelFormula1SeasonResult = TypedDict('ModelFormula1SeasonResult', {
    'date': NotRequired[str],
    'grand_prix': NotRequired[str],
    'laps': NotRequired[int],
    'meeting_id': NotRequired[int],
    'results_slug': NotRequired[str],
    'round': NotRequired[int],
    'team': NotRequired[str],
    'time': NotRequired[str],
    'winner': NotRequired[str],
    'winner_tla': NotRequired[str],
}, total=False)

ModelFormula1SeasonAwardsResponse = TypedDict('ModelFormula1SeasonAwardsResponse', {
    'award': NotRequired[str],
    'award_label': NotRequired[str],
    'count': NotRequired[int],
    'fetched_at': NotRequired[str],
    'rounds': NotRequired[list[ModelFormula1AwardRound]],
    'season': NotRequired[int],
    'source_url': NotRequired[str],
}, total=False)

ModelFormula1AwardRound = TypedDict('ModelFormula1AwardRound', {
    'grand_prix': NotRequired[str],
    'meeting_id': NotRequired[int],
    'round': NotRequired[int],
    'team': NotRequired[str],
    'time': NotRequired[str],
    'winner': NotRequired[str],
    'winner_tla': NotRequired[str],
}, total=False)

ModelFormula1RaceHubResponse = TypedDict('ModelFormula1RaceHubResponse', {
    'address': NotRequired[str],
    'circuit': NotRequired[ModelFormula1Circuit],
    'count': NotRequired[int],
    'description': NotRequired[str],
    'end_date': NotRequired[str],
    'event_slug': NotRequired[str],
    'event_status': NotRequired[str],
    'fetched_at': NotRequired[str],
    'location': NotRequired[str],
    'name': NotRequired[str],
    'official_name': NotRequired[str],
    'season': NotRequired[int],
    'sessions': NotRequired[list[ModelFormula1HubSession]],
    'source_url': NotRequired[str],
    'start_date': NotRequired[str],
    'top_results': NotRequired[list[ModelFormula1HubResultRow]],
}, total=False)

ModelFormula1HubResultRow = TypedDict('ModelFormula1HubResultRow', {
    'driver': NotRequired[str],
    'driver_tla': NotRequired[str],
    'points': NotRequired[float],
    'position': NotRequired[int],
    'time': NotRequired[str],
}, total=False)

ModelFormula1HubSession = TypedDict('ModelFormula1HubSession', {
    'anchor': NotRequired[str],
    'end': NotRequired[str],
    'name': NotRequired[str],
    'start': NotRequired[str],
}, total=False)

ModelFormula1Circuit = TypedDict('ModelFormula1Circuit', {
    'first_grand_prix': NotRequired[int],
    'laps': NotRequired[int],
    'length_km': NotRequired[float],
    'length_text': NotRequired[str],
    'name': NotRequired[str],
}, total=False)

ModelFormula1RaceCalendarResponse = TypedDict('ModelFormula1RaceCalendarResponse', {
    'count': NotRequired[int],
    'fetched_at': NotRequired[str],
    'meetings': NotRequired[list[ModelFormula1CalendarMeeting]],
    'season': NotRequired[int],
    'source_url': NotRequired[str],
}, total=False)

ModelFormula1CalendarMeeting = TypedDict('ModelFormula1CalendarMeeting', {
    'completed': NotRequired[bool],
    'country': NotRequired[str],
    'date_text': NotRequired[str],
    'end_date': NotRequired[str],
    'event_slug': NotRequired[str],
    'is_test_event': NotRequired[bool],
    'official_name': NotRequired[str],
    'round': NotRequired[int],
    'short_name': NotRequired[str],
    'start_date': NotRequired[str],
    'status': NotRequired[str],
}, total=False)

ModelFormula1MeetingsResponse = TypedDict('ModelFormula1MeetingsResponse', {
    'count': NotRequired[int],
    'fetched_at': NotRequired[str],
    'meetings': NotRequired[list[ModelFormula1Meeting]],
    'season': NotRequired[int],
    'source_url': NotRequired[str],
}, total=False)

ModelFormula1Meeting = TypedDict('ModelFormula1Meeting', {
    'date': NotRequired[str],
    'grand_prix': NotRequired[str],
    'laps': NotRequired[int],
    'meeting_id': NotRequired[int],
    'results_slug': NotRequired[str],
    'round': NotRequired[int],
    'team': NotRequired[str],
    'time': NotRequired[str],
    'winner': NotRequired[str],
    'winner_tla': NotRequired[str],
}, total=False)

ModelFormula1JsonteamAssemblyResponse = TypedDict('ModelFormula1JsonteamAssemblyResponse', {
    'count': NotRequired[int],
    'data': NotRequired[dict[str, Any]],
    'fetched_at': NotRequired[str],
    'params': NotRequired[dict[str, str]],
    'resource': NotRequired[str],
    'source_url': NotRequired[str],
}, total=False)

ModelFormula1JsonseasonAwardResponse = TypedDict('ModelFormula1JsonseasonAwardResponse', {
    'count': NotRequired[int],
    'data': NotRequired[dict[str, Any]],
    'fetched_at': NotRequired[str],
    'params': NotRequired[dict[str, str]],
    'resource': NotRequired[str],
    'source_url': NotRequired[str],
}, total=False)

ModelFormula1JsonresultsResponse = TypedDict('ModelFormula1JsonresultsResponse', {
    'count': NotRequired[int],
    'data': NotRequired[dict[str, Any]],
    'fetched_at': NotRequired[str],
    'params': NotRequired[dict[str, str]],
    'resource': NotRequired[str],
    'source_url': NotRequired[str],
}, total=False)

ModelFormula1JsonraceAssemblyResponse = TypedDict('ModelFormula1JsonraceAssemblyResponse', {
    'count': NotRequired[int],
    'data': NotRequired[dict[str, Any]],
    'fetched_at': NotRequired[str],
    'params': NotRequired[dict[str, str]],
    'resource': NotRequired[str],
    'source_url': NotRequired[str],
}, total=False)

ModelFormula1JsonmeetingsResponse = TypedDict('ModelFormula1JsonmeetingsResponse', {
    'count': NotRequired[int],
    'fetched_at': NotRequired[str],
    'meetings': NotRequired[list[ModelFormula1JsonmeetingOption]],
    'season': NotRequired[int],
    'source_url': NotRequired[str],
}, total=False)

ModelFormula1JsonmeetingOption = TypedDict('ModelFormula1JsonmeetingOption', {
    'isDefault': NotRequired[bool],
    'meetingCountryCode': NotRequired[str],
    'meetingIsoCountryName': NotRequired[str],
    'text': NotRequired[str],
    'value': NotRequired[int],
}, total=False)

ModelFormula1JsonmeetingDatasetsResponse = TypedDict('ModelFormula1JsonmeetingDatasetsResponse', {
    'count': NotRequired[int],
    'datasets': NotRequired[list[ModelFormula1JsondatasetOption]],
    'fetched_at': NotRequired[str],
    'meeting_id': NotRequired[int],
    'season': NotRequired[int],
    'source_url': NotRequired[str],
}, total=False)

ModelFormula1JsondatasetOption = TypedDict('ModelFormula1JsondatasetOption', {
    'editorialSessionType': NotRequired[str],
    'isAvailable': NotRequired[bool],
    'isSessionResult': NotRequired[bool],
    'text': NotRequired[str],
    'value': NotRequired[str],
}, total=False)

ModelFormula1JsoneventTrackerResponse = TypedDict('ModelFormula1JsoneventTrackerResponse', {
    'count': NotRequired[int],
    'data': NotRequired[dict[str, Any]],
    'fetched_at': NotRequired[str],
    'params': NotRequired[dict[str, str]],
    'resource': NotRequired[str],
    'source_url': NotRequired[str],
}, total=False)

ModelFormula1JsoneditorialResponse = TypedDict('ModelFormula1JsoneditorialResponse', {
    'count': NotRequired[int],
    'data': NotRequired[dict[str, Any]],
    'fetched_at': NotRequired[str],
    'params': NotRequired[dict[str, str]],
    'resource': NotRequired[str],
    'source_url': NotRequired[str],
}, total=False)

ModelFormula1JsondriversResponse = TypedDict('ModelFormula1JsondriversResponse', {
    'count': NotRequired[int],
    'drivers': NotRequired[list[ModelFormula1JsondriverOption]],
    'fetched_at': NotRequired[str],
    'season': NotRequired[int],
    'source_url': NotRequired[str],
}, total=False)

ModelFormula1JsondriverOption = TypedDict('ModelFormula1JsondriverOption', {
    'driverAvatarImage': NotRequired[ModelFormula1Jsonimage],
    'driverFirstName': NotRequired[str],
    'driverLastName': NotRequired[str],
    'driverNameFormat': NotRequired[str],
    'driverShortName': NotRequired[str],
    'teamAccessibleColourCode': NotRequired[str],
    'teamColourCode': NotRequired[str],
    'text': NotRequired[str],
    'value': NotRequired[str],
}, total=False)

ModelFormula1Jsonimage = TypedDict('ModelFormula1Jsonimage', {
    'default_image': NotRequired[str],
    'public_id': NotRequired[str],
}, total=False)

ModelFormula1JsondriverAssemblyResponse = TypedDict('ModelFormula1JsondriverAssemblyResponse', {
    'count': NotRequired[int],
    'data': NotRequired[dict[str, Any]],
    'fetched_at': NotRequired[str],
    'params': NotRequired[dict[str, str]],
    'resource': NotRequired[str],
    'source_url': NotRequired[str],
}, total=False)

ModelFormula1JsonconstructorsResponse = TypedDict('ModelFormula1JsonconstructorsResponse', {
    'constructors': NotRequired[list[ModelFormula1JsonconstructorOption]],
    'count': NotRequired[int],
    'fetched_at': NotRequired[str],
    'season': NotRequired[int],
    'source_url': NotRequired[str],
}, total=False)

ModelFormula1JsonconstructorOption = TypedDict('ModelFormula1JsonconstructorOption', {
    'teamAccessibleColourCode': NotRequired[str],
    'teamColourCode': NotRequired[str],
    'teamLogoImage': NotRequired[ModelFormula1Jsonimage],
    'text': NotRequired[str],
    'value': NotRequired[str],
}, total=False)

ModelFormula1JsonawardsResponse = TypedDict('ModelFormula1JsonawardsResponse', {
    'awards': NotRequired[list[ModelFormula1JsonawardOption]],
    'count': NotRequired[int],
    'fetched_at': NotRequired[str],
    'season': NotRequired[int],
    'source_url': NotRequired[str],
}, total=False)

ModelFormula1JsonawardOption = TypedDict('ModelFormula1JsonawardOption', {
    'text': NotRequired[str],
    'value': NotRequired[str],
}, total=False)

ModelFormula1FiltersResponse = TypedDict('ModelFormula1FiltersResponse', {
    'count': NotRequired[int],
    'data': NotRequired[ModelFormula1FiltersData],
    'fetched_at': NotRequired[str],
    'source_url': NotRequired[str],
}, total=False)

ModelFormula1FiltersData = TypedDict('ModelFormula1FiltersData', {
    'awards': NotRequired[list[ModelFormula1AwardEnum]],
    'current_season': NotRequired[int],
    'json_assemblies': NotRequired[list[ModelFormula1EnumValue]],
    'json_awards': NotRequired[list[ModelFormula1EnumValue]],
    'json_editorial_resources': NotRequired[list[ModelFormula1EnumValue]],
    'json_results_datasets': NotRequired[list[ModelFormula1EnumValue]],
    'json_season_ranges': NotRequired[list[ModelFormula1SeasonRange]],
    'notes': NotRequired[list[str]],
    'season_ranges': NotRequired[list[ModelFormula1SeasonRange]],
    'session_views': NotRequired[list[ModelFormula1SessionEnum]],
    'verified_on': NotRequired[str],
}, total=False)

ModelFormula1SessionEnum = TypedDict('ModelFormula1SessionEnum', {
    'label': NotRequired[str],
    'value': NotRequired[str],
}, total=False)

ModelFormula1SeasonRange = TypedDict('ModelFormula1SeasonRange', {
    'max': NotRequired[int],
    'min': NotRequired[int],
    'resource': NotRequired[str],
}, total=False)

ModelFormula1EnumValue = TypedDict('ModelFormula1EnumValue', {
    'value': NotRequired[str],
}, total=False)

ModelFormula1AwardEnum = TypedDict('ModelFormula1AwardEnum', {
    'label': NotRequired[str],
    'value': NotRequired[str],
}, total=False)

ModelFormula1FantasyTranslationsResponse = TypedDict('ModelFormula1FantasyTranslationsResponse', {
    'count': NotRequired[int],
    'data': NotRequired[dict[str, Any]],
    'fetched_at': NotRequired[str],
    'params': NotRequired[dict[str, str]],
    'resource': NotRequired[str],
    'source_url': NotRequired[str],
}, total=False)

ModelFormula1FantasyScheduleResponse = TypedDict('ModelFormula1FantasyScheduleResponse', {
    'count': NotRequired[int],
    'data': NotRequired[dict[str, Any]],
    'fetched_at': NotRequired[str],
    'params': NotRequired[dict[str, str]],
    'resource': NotRequired[str],
    'source_url': NotRequired[str],
}, total=False)

ModelFormula1FantasyReferenceResponse = TypedDict('ModelFormula1FantasyReferenceResponse', {
    'count': NotRequired[int],
    'data': NotRequired[dict[str, Any]],
    'fetched_at': NotRequired[str],
    'params': NotRequired[dict[str, str]],
    'resource': NotRequired[str],
    'source_url': NotRequired[str],
}, total=False)

ModelFormula1FantasyPlayersResponse = TypedDict('ModelFormula1FantasyPlayersResponse', {
    'count': NotRequired[int],
    'data': NotRequired[dict[str, Any]],
    'fetched_at': NotRequired[str],
    'params': NotRequired[dict[str, str]],
    'resource': NotRequired[str],
    'source_url': NotRequired[str],
}, total=False)

ModelFormula1FantasyPlayerStatsResponse = TypedDict('ModelFormula1FantasyPlayerStatsResponse', {
    'count': NotRequired[int],
    'data': NotRequired[dict[str, Any]],
    'fetched_at': NotRequired[str],
    'params': NotRequired[dict[str, str]],
    'resource': NotRequired[str],
    'source_url': NotRequired[str],
}, total=False)

ModelFormula1FantasyCircuitsResponse = TypedDict('ModelFormula1FantasyCircuitsResponse', {
    'count': NotRequired[int],
    'data': NotRequired[dict[str, Any]],
    'fetched_at': NotRequired[str],
    'params': NotRequired[dict[str, str]],
    'resource': NotRequired[str],
    'source_url': NotRequired[str],
}, total=False)

ModelFormula1DriverStandingsResponse = TypedDict('ModelFormula1DriverStandingsResponse', {
    'count': NotRequired[int],
    'fetched_at': NotRequired[str],
    'season': NotRequired[int],
    'source_url': NotRequired[str],
    'standings': NotRequired[list[ModelFormula1DriverStanding]],
}, total=False)

ModelFormula1DriverStanding = TypedDict('ModelFormula1DriverStanding', {
    'driver': NotRequired[str],
    'driver_code': NotRequired[str],
    'driver_slug': NotRequired[str],
    'driver_tla': NotRequired[str],
    'driver_url': NotRequired[str],
    'nationality': NotRequired[str],
    'points': NotRequired[float],
    'position': NotRequired[int],
    'team': NotRequired[str],
    'team_slug': NotRequired[str],
    'team_url': NotRequired[str],
}, total=False)

ModelFormula1DriverSeasonResultsResponse = TypedDict('ModelFormula1DriverSeasonResultsResponse', {
    'count': NotRequired[int],
    'driver': NotRequired[str],
    'driver_code': NotRequired[str],
    'driver_slug': NotRequired[str],
    'fetched_at': NotRequired[str],
    'rounds': NotRequired[list[ModelFormula1DriverSeasonRound]],
    'season': NotRequired[int],
    'source_url': NotRequired[str],
}, total=False)

ModelFormula1DriverSeasonRound = TypedDict('ModelFormula1DriverSeasonRound', {
    'date': NotRequired[str],
    'grand_prix': NotRequired[str],
    'points': NotRequired[float],
    'position': NotRequired[int],
    'position_text': NotRequired[str],
    'round': NotRequired[int],
    'team': NotRequired[str],
}, total=False)

ModelFormula1DriverGridResponse = TypedDict('ModelFormula1DriverGridResponse', {
    'count': NotRequired[int],
    'drivers': NotRequired[list[ModelFormula1GridDriver]],
    'fetched_at': NotRequired[str],
    'season': NotRequired[int],
    'source_url': NotRequired[str],
}, total=False)

ModelFormula1GridDriver = TypedDict('ModelFormula1GridDriver', {
    'country': NotRequired[str],
    'first_name': NotRequired[str],
    'full_name': NotRequired[str],
    'last_name': NotRequired[str],
    'slug': NotRequired[str],
    'team': NotRequired[str],
    'team_colour': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelFormula1DriverResponse = TypedDict('ModelFormula1DriverResponse', {
    'count': NotRequired[int],
    'driver': NotRequired[ModelFormula1DriverInfo],
    'fetched_at': NotRequired[str],
    'source_url': NotRequired[str],
}, total=False)

ModelFormula1DriverInfo = TypedDict('ModelFormula1DriverInfo', {
    'career_stats': NotRequired[list[ModelFormula1Stat]],
    'country': NotRequired[str],
    'first_name': NotRequired[str],
    'full_name': NotRequired[str],
    'last_name': NotRequired[str],
    'number': NotRequired[str],
    'profile_stats': NotRequired[list[ModelFormula1Stat]],
    'season': NotRequired[int],
    'season_stats': NotRequired[list[ModelFormula1Stat]],
    'slug': NotRequired[str],
    'team': NotRequired[str],
}, total=False)

Formula1DriverResponse = Any
Formula1DriverParams = TypedDict('Formula1DriverParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'driver_slug': Required[str],
}, total=False)

Formula1DriverGridResponse = Any
Formula1DriverGridParams = TypedDict('Formula1DriverGridParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

Formula1DriverSeasonResultsResponse = Any
Formula1DriverSeasonResultsParams = TypedDict('Formula1DriverSeasonResultsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'driver_code': Required[str],
    'season': NotRequired[int],
    'driver_slug': NotRequired[str],
}, total=False)

Formula1DriverStandingsResponse = Any
Formula1DriverStandingsParams = TypedDict('Formula1DriverStandingsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'season': NotRequired[int],
}, total=False)

Formula1FantasyCircuitsResponse = Any
Formula1FantasyCircuitsParams = TypedDict('Formula1FantasyCircuitsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

Formula1FantasyPlayerStatsResponse = Any
Formula1FantasyPlayerStatsParams = TypedDict('Formula1FantasyPlayerStatsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'player_id': Required[int],
}, total=False)

Formula1FantasyPlayersResponse = Any
Formula1FantasyPlayersParams = TypedDict('Formula1FantasyPlayersParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'gameday_id': Required[int],
}, total=False)

Formula1FantasyReferenceResponse = Any
Formula1FantasyReferenceParams = TypedDict('Formula1FantasyReferenceParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'resource': Required[Literal['boosters', 'constraints', 'countries', 'live-state', 'web-config', 'web-config-bundle', 'cloudinary', 'menu-items', 'partners', 'eos-config', 'mini-leagues']],
}, total=False)

Formula1FantasyScheduleResponse = Any
Formula1FantasyScheduleParams = TypedDict('Formula1FantasyScheduleParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'view': NotRequired[Literal['sessions', 'combined']],
}, total=False)

Formula1FantasyTranslationsResponse = Any
Formula1FantasyTranslationsParams = TypedDict('Formula1FantasyTranslationsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'language': NotRequired[Literal['en', 'de', 'es', 'fr', 'it', 'nl', 'pt-br']],
}, total=False)

Formula1FiltersResponse = Any
Formula1FiltersParams = TypedDict('Formula1FiltersParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

Formula1JsonAwardsResponse = Any
Formula1JsonAwardsParams = TypedDict('Formula1JsonAwardsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'season': Required[int],
}, total=False)

Formula1JsonConstructorsResponse = Any
Formula1JsonConstructorsParams = TypedDict('Formula1JsonConstructorsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'season': Required[int],
}, total=False)

Formula1JsonDriverAssemblyResponse = Any
Formula1JsonDriverAssemblyParams = TypedDict('Formula1JsonDriverAssemblyParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'reference': NotRequired[str],
    'identifier': NotRequired[str],
}, total=False)

Formula1JsonDriversResponse = Any
Formula1JsonDriversParams = TypedDict('Formula1JsonDriversParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'season': Required[int],
}, total=False)

Formula1JsonEditorialResponse = Any
Formula1JsonEditorialParams = TypedDict('Formula1JsonEditorialParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'resource': Required[Literal['events', 'driver-listing', 'constructor-listing', 'race-calendar', 'results-archive']],
    'season': NotRequired[int],
}, total=False)

Formula1JsonEventTrackerResponse = Any
Formula1JsonEventTrackerParams = TypedDict('Formula1JsonEventTrackerParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

Formula1JsonMeetingDatasetsResponse = Any
Formula1JsonMeetingDatasetsParams = TypedDict('Formula1JsonMeetingDatasetsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'season': Required[int],
    'meeting': Required[int],
}, total=False)

Formula1JsonMeetingsResponse = Any
Formula1JsonMeetingsParams = TypedDict('Formula1JsonMeetingsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'season': Required[int],
}, total=False)

Formula1JsonRaceAssemblyResponse = Any
Formula1JsonRaceAssemblyParams = TypedDict('Formula1JsonRaceAssemblyParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'meeting': NotRequired[int],
    'season': NotRequired[int],
    'identifier': NotRequired[str],
}, total=False)

Formula1JsonResultsResponse = Any
Formula1JsonResultsParams = TypedDict('Formula1JsonResultsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'meeting': Required[int],
    'dataset': Required[Literal['race', 'qualifying', 'starting-grid', 'pitstops', 'fastestlaps', 'sprint', 'sprint-grid', 'sprint-shootout', 'practice']],
    'session': NotRequired[int],
}, total=False)

Formula1JsonSeasonAwardResponse = Any
Formula1JsonSeasonAwardParams = TypedDict('Formula1JsonSeasonAwardParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'season': Required[int],
    'award': Required[Literal['fastest-laps', 'pole-positions', 'fastest-pit-stops', 'driver-of-the-day']],
}, total=False)

Formula1JsonTeamAssemblyResponse = Any
Formula1JsonTeamAssemblyParams = TypedDict('Formula1JsonTeamAssemblyParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'key': NotRequired[str],
    'identifier': NotRequired[str],
}, total=False)

Formula1MeetingsResponse = Any
Formula1MeetingsParams = TypedDict('Formula1MeetingsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'season': NotRequired[int],
}, total=False)

Formula1RaceCalendarResponse = Any
Formula1RaceCalendarParams = TypedDict('Formula1RaceCalendarParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'season': NotRequired[int],
}, total=False)

Formula1RaceHubResponse = Any
Formula1RaceHubParams = TypedDict('Formula1RaceHubParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'event_slug': Required[str],
    'season': NotRequired[int],
}, total=False)

Formula1SeasonAwardsResponse = Any
Formula1SeasonAwardsParams = TypedDict('Formula1SeasonAwardsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'season': NotRequired[int],
    'award': Required[Literal['fastest-laps', 'pole-positions', 'fastest-pit-stops', 'driver-of-the-day']],
}, total=False)

Formula1SeasonResultsResponse = Any
Formula1SeasonResultsParams = TypedDict('Formula1SeasonResultsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'season': NotRequired[int],
}, total=False)

Formula1SeasonsResponse = Any
Formula1SeasonsParams = TypedDict('Formula1SeasonsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

Formula1SessionResultsResponse = Any
Formula1SessionResultsParams = TypedDict('Formula1SessionResultsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'meeting_id': Required[int],
    'session': Required[Literal['race-result', 'qualifying', 'starting-grid', 'practice-1', 'practice-2', 'practice-3', 'pit-stop-summary', 'fastest-laps', 'sprint-results', 'sprint-grid', 'sprint-qualifying']],
    'season': NotRequired[int],
    'meeting_slug': NotRequired[str],
}, total=False)

Formula1TeamResponse = Any
Formula1TeamParams = TypedDict('Formula1TeamParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'team_slug': Required[str],
}, total=False)

Formula1TeamGridResponse = Any
Formula1TeamGridParams = TypedDict('Formula1TeamGridParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

Formula1TeamSeasonResultsResponse = Any
Formula1TeamSeasonResultsParams = TypedDict('Formula1TeamSeasonResultsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'team': Required[str],
    'season': NotRequired[int],
}, total=False)

Formula1TeamStandingsResponse = Any
Formula1TeamStandingsParams = TypedDict('Formula1TeamStandingsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'season': NotRequired[int],
}, total=False)

class Formula1Group:
    @overload
    def driver(self, **params: Unpack[Formula1DriverStreamParams]) -> BinaryIO: ...
    @overload
    def driver(self, **params: Unpack[Formula1DriverTextResponseParams]) -> str: ...
    @overload
    def driver(self, **params: Unpack[Formula1DriverDefaultParams]) -> Formula1DriverResponse: ...
    @overload
    def driver_grid(self, **params: Unpack[Formula1DriverGridStreamParams]) -> BinaryIO: ...
    @overload
    def driver_grid(self, **params: Unpack[Formula1DriverGridTextResponseParams]) -> str: ...
    @overload
    def driver_grid(self, **params: Unpack[Formula1DriverGridDefaultParams]) -> Formula1DriverGridResponse: ...
    @overload
    def driver_season_results(self, **params: Unpack[Formula1DriverSeasonResultsStreamParams]) -> BinaryIO: ...
    @overload
    def driver_season_results(self, **params: Unpack[Formula1DriverSeasonResultsTextResponseParams]) -> str: ...
    @overload
    def driver_season_results(self, **params: Unpack[Formula1DriverSeasonResultsDefaultParams]) -> Formula1DriverSeasonResultsResponse: ...
    @overload
    def driver_standings(self, **params: Unpack[Formula1DriverStandingsStreamParams]) -> BinaryIO: ...
    @overload
    def driver_standings(self, **params: Unpack[Formula1DriverStandingsTextResponseParams]) -> str: ...
    @overload
    def driver_standings(self, **params: Unpack[Formula1DriverStandingsDefaultParams]) -> Formula1DriverStandingsResponse: ...
    @overload
    def fantasy_circuits(self, **params: Unpack[Formula1FantasyCircuitsStreamParams]) -> BinaryIO: ...
    @overload
    def fantasy_circuits(self, **params: Unpack[Formula1FantasyCircuitsTextResponseParams]) -> str: ...
    @overload
    def fantasy_circuits(self, **params: Unpack[Formula1FantasyCircuitsDefaultParams]) -> Formula1FantasyCircuitsResponse: ...
    @overload
    def fantasy_player_stats(self, **params: Unpack[Formula1FantasyPlayerStatsStreamParams]) -> BinaryIO: ...
    @overload
    def fantasy_player_stats(self, **params: Unpack[Formula1FantasyPlayerStatsTextResponseParams]) -> str: ...
    @overload
    def fantasy_player_stats(self, **params: Unpack[Formula1FantasyPlayerStatsDefaultParams]) -> Formula1FantasyPlayerStatsResponse: ...
    @overload
    def fantasy_players(self, **params: Unpack[Formula1FantasyPlayersStreamParams]) -> BinaryIO: ...
    @overload
    def fantasy_players(self, **params: Unpack[Formula1FantasyPlayersTextResponseParams]) -> str: ...
    @overload
    def fantasy_players(self, **params: Unpack[Formula1FantasyPlayersDefaultParams]) -> Formula1FantasyPlayersResponse: ...
    @overload
    def fantasy_reference(self, **params: Unpack[Formula1FantasyReferenceStreamParams]) -> BinaryIO: ...
    @overload
    def fantasy_reference(self, **params: Unpack[Formula1FantasyReferenceTextResponseParams]) -> str: ...
    @overload
    def fantasy_reference(self, **params: Unpack[Formula1FantasyReferenceDefaultParams]) -> Formula1FantasyReferenceResponse: ...
    @overload
    def fantasy_schedule(self, **params: Unpack[Formula1FantasyScheduleStreamParams]) -> BinaryIO: ...
    @overload
    def fantasy_schedule(self, **params: Unpack[Formula1FantasyScheduleTextResponseParams]) -> str: ...
    @overload
    def fantasy_schedule(self, **params: Unpack[Formula1FantasyScheduleDefaultParams]) -> Formula1FantasyScheduleResponse: ...
    @overload
    def fantasy_translations(self, **params: Unpack[Formula1FantasyTranslationsStreamParams]) -> BinaryIO: ...
    @overload
    def fantasy_translations(self, **params: Unpack[Formula1FantasyTranslationsTextResponseParams]) -> str: ...
    @overload
    def fantasy_translations(self, **params: Unpack[Formula1FantasyTranslationsDefaultParams]) -> Formula1FantasyTranslationsResponse: ...
    @overload
    def filters(self, **params: Unpack[Formula1FiltersStreamParams]) -> BinaryIO: ...
    @overload
    def filters(self, **params: Unpack[Formula1FiltersTextResponseParams]) -> str: ...
    @overload
    def filters(self, **params: Unpack[Formula1FiltersDefaultParams]) -> Formula1FiltersResponse: ...
    @overload
    def json_awards(self, **params: Unpack[Formula1JsonAwardsStreamParams]) -> BinaryIO: ...
    @overload
    def json_awards(self, **params: Unpack[Formula1JsonAwardsTextResponseParams]) -> str: ...
    @overload
    def json_awards(self, **params: Unpack[Formula1JsonAwardsDefaultParams]) -> Formula1JsonAwardsResponse: ...
    @overload
    def json_constructors(self, **params: Unpack[Formula1JsonConstructorsStreamParams]) -> BinaryIO: ...
    @overload
    def json_constructors(self, **params: Unpack[Formula1JsonConstructorsTextResponseParams]) -> str: ...
    @overload
    def json_constructors(self, **params: Unpack[Formula1JsonConstructorsDefaultParams]) -> Formula1JsonConstructorsResponse: ...
    @overload
    def json_driver_assembly(self, **params: Unpack[Formula1JsonDriverAssemblyStreamParams]) -> BinaryIO: ...
    @overload
    def json_driver_assembly(self, **params: Unpack[Formula1JsonDriverAssemblyTextResponseParams]) -> str: ...
    @overload
    def json_driver_assembly(self, **params: Unpack[Formula1JsonDriverAssemblyDefaultParams]) -> Formula1JsonDriverAssemblyResponse: ...
    @overload
    def json_drivers(self, **params: Unpack[Formula1JsonDriversStreamParams]) -> BinaryIO: ...
    @overload
    def json_drivers(self, **params: Unpack[Formula1JsonDriversTextResponseParams]) -> str: ...
    @overload
    def json_drivers(self, **params: Unpack[Formula1JsonDriversDefaultParams]) -> Formula1JsonDriversResponse: ...
    @overload
    def json_editorial(self, **params: Unpack[Formula1JsonEditorialStreamParams]) -> BinaryIO: ...
    @overload
    def json_editorial(self, **params: Unpack[Formula1JsonEditorialTextResponseParams]) -> str: ...
    @overload
    def json_editorial(self, **params: Unpack[Formula1JsonEditorialDefaultParams]) -> Formula1JsonEditorialResponse: ...
    @overload
    def json_event_tracker(self, **params: Unpack[Formula1JsonEventTrackerStreamParams]) -> BinaryIO: ...
    @overload
    def json_event_tracker(self, **params: Unpack[Formula1JsonEventTrackerTextResponseParams]) -> str: ...
    @overload
    def json_event_tracker(self, **params: Unpack[Formula1JsonEventTrackerDefaultParams]) -> Formula1JsonEventTrackerResponse: ...
    @overload
    def json_meeting_datasets(self, **params: Unpack[Formula1JsonMeetingDatasetsStreamParams]) -> BinaryIO: ...
    @overload
    def json_meeting_datasets(self, **params: Unpack[Formula1JsonMeetingDatasetsTextResponseParams]) -> str: ...
    @overload
    def json_meeting_datasets(self, **params: Unpack[Formula1JsonMeetingDatasetsDefaultParams]) -> Formula1JsonMeetingDatasetsResponse: ...
    @overload
    def json_meetings(self, **params: Unpack[Formula1JsonMeetingsStreamParams]) -> BinaryIO: ...
    @overload
    def json_meetings(self, **params: Unpack[Formula1JsonMeetingsTextResponseParams]) -> str: ...
    @overload
    def json_meetings(self, **params: Unpack[Formula1JsonMeetingsDefaultParams]) -> Formula1JsonMeetingsResponse: ...
    @overload
    def json_race_assembly(self, **params: Unpack[Formula1JsonRaceAssemblyStreamParams]) -> BinaryIO: ...
    @overload
    def json_race_assembly(self, **params: Unpack[Formula1JsonRaceAssemblyTextResponseParams]) -> str: ...
    @overload
    def json_race_assembly(self, **params: Unpack[Formula1JsonRaceAssemblyDefaultParams]) -> Formula1JsonRaceAssemblyResponse: ...
    @overload
    def json_results(self, **params: Unpack[Formula1JsonResultsStreamParams]) -> BinaryIO: ...
    @overload
    def json_results(self, **params: Unpack[Formula1JsonResultsTextResponseParams]) -> str: ...
    @overload
    def json_results(self, **params: Unpack[Formula1JsonResultsDefaultParams]) -> Formula1JsonResultsResponse: ...
    @overload
    def json_season_award(self, **params: Unpack[Formula1JsonSeasonAwardStreamParams]) -> BinaryIO: ...
    @overload
    def json_season_award(self, **params: Unpack[Formula1JsonSeasonAwardTextResponseParams]) -> str: ...
    @overload
    def json_season_award(self, **params: Unpack[Formula1JsonSeasonAwardDefaultParams]) -> Formula1JsonSeasonAwardResponse: ...
    @overload
    def json_team_assembly(self, **params: Unpack[Formula1JsonTeamAssemblyStreamParams]) -> BinaryIO: ...
    @overload
    def json_team_assembly(self, **params: Unpack[Formula1JsonTeamAssemblyTextResponseParams]) -> str: ...
    @overload
    def json_team_assembly(self, **params: Unpack[Formula1JsonTeamAssemblyDefaultParams]) -> Formula1JsonTeamAssemblyResponse: ...
    @overload
    def meetings(self, **params: Unpack[Formula1MeetingsStreamParams]) -> BinaryIO: ...
    @overload
    def meetings(self, **params: Unpack[Formula1MeetingsTextResponseParams]) -> str: ...
    @overload
    def meetings(self, **params: Unpack[Formula1MeetingsDefaultParams]) -> Formula1MeetingsResponse: ...
    @overload
    def race_calendar(self, **params: Unpack[Formula1RaceCalendarStreamParams]) -> BinaryIO: ...
    @overload
    def race_calendar(self, **params: Unpack[Formula1RaceCalendarTextResponseParams]) -> str: ...
    @overload
    def race_calendar(self, **params: Unpack[Formula1RaceCalendarDefaultParams]) -> Formula1RaceCalendarResponse: ...
    @overload
    def race_hub(self, **params: Unpack[Formula1RaceHubStreamParams]) -> BinaryIO: ...
    @overload
    def race_hub(self, **params: Unpack[Formula1RaceHubTextResponseParams]) -> str: ...
    @overload
    def race_hub(self, **params: Unpack[Formula1RaceHubDefaultParams]) -> Formula1RaceHubResponse: ...
    @overload
    def season_awards(self, **params: Unpack[Formula1SeasonAwardsStreamParams]) -> BinaryIO: ...
    @overload
    def season_awards(self, **params: Unpack[Formula1SeasonAwardsTextResponseParams]) -> str: ...
    @overload
    def season_awards(self, **params: Unpack[Formula1SeasonAwardsDefaultParams]) -> Formula1SeasonAwardsResponse: ...
    @overload
    def season_results(self, **params: Unpack[Formula1SeasonResultsStreamParams]) -> BinaryIO: ...
    @overload
    def season_results(self, **params: Unpack[Formula1SeasonResultsTextResponseParams]) -> str: ...
    @overload
    def season_results(self, **params: Unpack[Formula1SeasonResultsDefaultParams]) -> Formula1SeasonResultsResponse: ...
    @overload
    def seasons(self, **params: Unpack[Formula1SeasonsStreamParams]) -> BinaryIO: ...
    @overload
    def seasons(self, **params: Unpack[Formula1SeasonsTextResponseParams]) -> str: ...
    @overload
    def seasons(self, **params: Unpack[Formula1SeasonsDefaultParams]) -> Formula1SeasonsResponse: ...
    @overload
    def session_results(self, **params: Unpack[Formula1SessionResultsStreamParams]) -> BinaryIO: ...
    @overload
    def session_results(self, **params: Unpack[Formula1SessionResultsTextResponseParams]) -> str: ...
    @overload
    def session_results(self, **params: Unpack[Formula1SessionResultsDefaultParams]) -> Formula1SessionResultsResponse: ...
    @overload
    def team(self, **params: Unpack[Formula1TeamStreamParams]) -> BinaryIO: ...
    @overload
    def team(self, **params: Unpack[Formula1TeamTextResponseParams]) -> str: ...
    @overload
    def team(self, **params: Unpack[Formula1TeamDefaultParams]) -> Formula1TeamResponse: ...
    @overload
    def team_grid(self, **params: Unpack[Formula1TeamGridStreamParams]) -> BinaryIO: ...
    @overload
    def team_grid(self, **params: Unpack[Formula1TeamGridTextResponseParams]) -> str: ...
    @overload
    def team_grid(self, **params: Unpack[Formula1TeamGridDefaultParams]) -> Formula1TeamGridResponse: ...
    @overload
    def team_season_results(self, **params: Unpack[Formula1TeamSeasonResultsStreamParams]) -> BinaryIO: ...
    @overload
    def team_season_results(self, **params: Unpack[Formula1TeamSeasonResultsTextResponseParams]) -> str: ...
    @overload
    def team_season_results(self, **params: Unpack[Formula1TeamSeasonResultsDefaultParams]) -> Formula1TeamSeasonResultsResponse: ...
    @overload
    def team_standings(self, **params: Unpack[Formula1TeamStandingsStreamParams]) -> BinaryIO: ...
    @overload
    def team_standings(self, **params: Unpack[Formula1TeamStandingsTextResponseParams]) -> str: ...
    @overload
    def team_standings(self, **params: Unpack[Formula1TeamStandingsDefaultParams]) -> Formula1TeamStandingsResponse: ...

OperationId = Literal[
    'formula1-driver',
    'formula1-driver-grid',
    'formula1-driver-season-results',
    'formula1-driver-standings',
    'formula1-fantasy-circuits',
    'formula1-fantasy-player-stats',
    'formula1-fantasy-players',
    'formula1-fantasy-reference',
    'formula1-fantasy-schedule',
    'formula1-fantasy-translations',
    'formula1-filters',
    'formula1-json-awards',
    'formula1-json-constructors',
    'formula1-json-driver-assembly',
    'formula1-json-drivers',
    'formula1-json-editorial',
    'formula1-json-event-tracker',
    'formula1-json-meeting-datasets',
    'formula1-json-meetings',
    'formula1-json-race-assembly',
    'formula1-json-results',
    'formula1-json-season-award',
    'formula1-json-team-assembly',
    'formula1-meetings',
    'formula1-race-calendar',
    'formula1-race-hub',
    'formula1-season-awards',
    'formula1-season-results',
    'formula1-seasons',
    'formula1-session-results',
    'formula1-team',
    'formula1-team-grid',
    'formula1-team-season-results',
    'formula1-team-standings',
]

class CrawloraClient:
    formula1: Formula1Group
    api_key: str
    jwt_token: str
    base_url: str
    timeout: float
    retries: int
    retry_delay: float
    max_retry_delay: float
    retry_statuses: frozenset[int] | None
    retry_predicate: Callable[[int, BaseException | None], bool] | None
    on_retry: Callable[[int, BaseException, float], None] | None
    request_id: bool
    idempotency_keys: bool
    rate_limit: float | None
    max_concurrency: int | None
    logger: Callable[[Mapping[str, Any]], None] | None
    before_request: list[Callable[[dict[str, Any]], None]]
    after_response: list[Callable[[str, int, Mapping[str, str], Any], Any]]
    headers: dict[str, str]
    user_agent: str
    def _is_retryable(self, status: int, exc: BaseException | None) -> bool: ...
    def _compute_retry_delay(self, attempt: int, headers: Mapping[str, str]) -> float: ...
    def _log(self, event: Mapping[str, Any]) -> None: ...
    def __init__(
        self,
        *,
        api_key: str | None = ...,
        jwt_token: str | None = ...,
        base_url: str | None = ...,
        timeout: float = ...,
        retries: int = ...,
        retry_delay: float = ...,
        max_retry_delay: float = ...,
        retry_statuses: Iterable[int] | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
        on_retry: Callable[[int, BaseException, float], None] | None = ...,
        request_id: bool = ...,
        idempotency_keys: bool = ...,
        rate_limit: float | None = ...,
        max_concurrency: int | None = ...,
        logger: Callable[[Mapping[str, Any]], None] | None = ...,
        before_request: Callable[[dict[str, Any]], None] | Iterable[Callable[[dict[str, Any]], None]] | None = ...,
        after_response: Callable[[str, int, Mapping[str, str], Any], Any] | Iterable[Callable[[str, int, Mapping[str, str], Any], Any]] | None = ...,
        headers: Mapping[str, str] | None = ...,
        user_agent: str | None = ...,
        transport: Callable[..., Any] | None = ...,
    ) -> None: ...
    def close(self) -> None: ...
    def __enter__(self) -> CrawloraClient: ...
    def __exit__(self, *exc: Any) -> None: ...
    def paginate(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        page_param: str | None = ...,
        cursor_param: str | None = ...,
        next_cursor: Callable[[Any], Any] | None = ...,
        start: Any = ...,
        step: int = ...,
        max_pages: int | None = ...,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
    ) -> Iterator[Any]: ...
    def paginate_items(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        items: Callable[[Any], Any] | None = ...,
        page_param: str | None = ...,
        cursor_param: str | None = ...,
        next_cursor: Callable[[Any], Any] | None = ...,
        start: Any = ...,
        step: int = ...,
        max_pages: int | None = ...,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
    ) -> Iterator[Any]: ...
    @overload
    def operation(
        self,
        operation_id: Literal['formula1-driver'],
        params: Formula1DriverParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Formula1DriverResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['formula1-driver-grid'],
        params: Formula1DriverGridParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Formula1DriverGridResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['formula1-driver-season-results'],
        params: Formula1DriverSeasonResultsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Formula1DriverSeasonResultsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['formula1-driver-standings'],
        params: Formula1DriverStandingsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Formula1DriverStandingsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['formula1-fantasy-circuits'],
        params: Formula1FantasyCircuitsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Formula1FantasyCircuitsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['formula1-fantasy-player-stats'],
        params: Formula1FantasyPlayerStatsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Formula1FantasyPlayerStatsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['formula1-fantasy-players'],
        params: Formula1FantasyPlayersParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Formula1FantasyPlayersResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['formula1-fantasy-reference'],
        params: Formula1FantasyReferenceParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Formula1FantasyReferenceResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['formula1-fantasy-schedule'],
        params: Formula1FantasyScheduleParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Formula1FantasyScheduleResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['formula1-fantasy-translations'],
        params: Formula1FantasyTranslationsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Formula1FantasyTranslationsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['formula1-filters'],
        params: Formula1FiltersParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Formula1FiltersResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['formula1-json-awards'],
        params: Formula1JsonAwardsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Formula1JsonAwardsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['formula1-json-constructors'],
        params: Formula1JsonConstructorsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Formula1JsonConstructorsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['formula1-json-driver-assembly'],
        params: Formula1JsonDriverAssemblyParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Formula1JsonDriverAssemblyResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['formula1-json-drivers'],
        params: Formula1JsonDriversParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Formula1JsonDriversResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['formula1-json-editorial'],
        params: Formula1JsonEditorialParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Formula1JsonEditorialResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['formula1-json-event-tracker'],
        params: Formula1JsonEventTrackerParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Formula1JsonEventTrackerResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['formula1-json-meeting-datasets'],
        params: Formula1JsonMeetingDatasetsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Formula1JsonMeetingDatasetsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['formula1-json-meetings'],
        params: Formula1JsonMeetingsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Formula1JsonMeetingsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['formula1-json-race-assembly'],
        params: Formula1JsonRaceAssemblyParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Formula1JsonRaceAssemblyResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['formula1-json-results'],
        params: Formula1JsonResultsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Formula1JsonResultsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['formula1-json-season-award'],
        params: Formula1JsonSeasonAwardParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Formula1JsonSeasonAwardResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['formula1-json-team-assembly'],
        params: Formula1JsonTeamAssemblyParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Formula1JsonTeamAssemblyResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['formula1-meetings'],
        params: Formula1MeetingsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Formula1MeetingsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['formula1-race-calendar'],
        params: Formula1RaceCalendarParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Formula1RaceCalendarResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['formula1-race-hub'],
        params: Formula1RaceHubParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Formula1RaceHubResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['formula1-season-awards'],
        params: Formula1SeasonAwardsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Formula1SeasonAwardsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['formula1-season-results'],
        params: Formula1SeasonResultsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Formula1SeasonResultsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['formula1-seasons'],
        params: Formula1SeasonsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Formula1SeasonsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['formula1-session-results'],
        params: Formula1SessionResultsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Formula1SessionResultsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['formula1-team'],
        params: Formula1TeamParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Formula1TeamResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['formula1-team-grid'],
        params: Formula1TeamGridParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Formula1TeamGridResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['formula1-team-season-results'],
        params: Formula1TeamSeasonResultsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Formula1TeamSeasonResultsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['formula1-team-standings'],
        params: Formula1TeamStandingsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Formula1TeamStandingsResponse: ...
    @overload
    def operation(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Any: ...
    @overload
    def request(
        self,
        operation_id: Literal['formula1-driver'],
        params: Formula1DriverParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Formula1DriverResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['formula1-driver-grid'],
        params: Formula1DriverGridParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Formula1DriverGridResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['formula1-driver-season-results'],
        params: Formula1DriverSeasonResultsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Formula1DriverSeasonResultsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['formula1-driver-standings'],
        params: Formula1DriverStandingsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Formula1DriverStandingsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['formula1-fantasy-circuits'],
        params: Formula1FantasyCircuitsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Formula1FantasyCircuitsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['formula1-fantasy-player-stats'],
        params: Formula1FantasyPlayerStatsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Formula1FantasyPlayerStatsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['formula1-fantasy-players'],
        params: Formula1FantasyPlayersParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Formula1FantasyPlayersResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['formula1-fantasy-reference'],
        params: Formula1FantasyReferenceParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Formula1FantasyReferenceResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['formula1-fantasy-schedule'],
        params: Formula1FantasyScheduleParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Formula1FantasyScheduleResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['formula1-fantasy-translations'],
        params: Formula1FantasyTranslationsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Formula1FantasyTranslationsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['formula1-filters'],
        params: Formula1FiltersParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Formula1FiltersResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['formula1-json-awards'],
        params: Formula1JsonAwardsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Formula1JsonAwardsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['formula1-json-constructors'],
        params: Formula1JsonConstructorsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Formula1JsonConstructorsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['formula1-json-driver-assembly'],
        params: Formula1JsonDriverAssemblyParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Formula1JsonDriverAssemblyResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['formula1-json-drivers'],
        params: Formula1JsonDriversParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Formula1JsonDriversResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['formula1-json-editorial'],
        params: Formula1JsonEditorialParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Formula1JsonEditorialResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['formula1-json-event-tracker'],
        params: Formula1JsonEventTrackerParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Formula1JsonEventTrackerResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['formula1-json-meeting-datasets'],
        params: Formula1JsonMeetingDatasetsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Formula1JsonMeetingDatasetsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['formula1-json-meetings'],
        params: Formula1JsonMeetingsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Formula1JsonMeetingsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['formula1-json-race-assembly'],
        params: Formula1JsonRaceAssemblyParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Formula1JsonRaceAssemblyResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['formula1-json-results'],
        params: Formula1JsonResultsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Formula1JsonResultsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['formula1-json-season-award'],
        params: Formula1JsonSeasonAwardParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Formula1JsonSeasonAwardResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['formula1-json-team-assembly'],
        params: Formula1JsonTeamAssemblyParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Formula1JsonTeamAssemblyResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['formula1-meetings'],
        params: Formula1MeetingsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Formula1MeetingsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['formula1-race-calendar'],
        params: Formula1RaceCalendarParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Formula1RaceCalendarResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['formula1-race-hub'],
        params: Formula1RaceHubParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Formula1RaceHubResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['formula1-season-awards'],
        params: Formula1SeasonAwardsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Formula1SeasonAwardsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['formula1-season-results'],
        params: Formula1SeasonResultsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Formula1SeasonResultsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['formula1-seasons'],
        params: Formula1SeasonsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Formula1SeasonsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['formula1-session-results'],
        params: Formula1SessionResultsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Formula1SessionResultsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['formula1-team'],
        params: Formula1TeamParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Formula1TeamResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['formula1-team-grid'],
        params: Formula1TeamGridParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Formula1TeamGridResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['formula1-team-season-results'],
        params: Formula1TeamSeasonResultsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Formula1TeamSeasonResultsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['formula1-team-standings'],
        params: Formula1TeamStandingsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Formula1TeamStandingsResponse: ...
    @overload
    def request(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Any: ...

VERSION: str

# Internal helpers reused by the async client; not part of the public API.
def _build_request(base_url: str, operation: Mapping[str, Any], params: dict[str, Any]) -> tuple[Any, Any, dict[str, str]]: ...
def _merge_headers(*sources: Mapping[str, str]) -> dict[str, str]: ...
def _auth_headers(security: list[str], api_key: str, jwt_token: str) -> dict[str, str]: ...
def _ensure_request_id(headers: dict[str, str]) -> str: ...
def _header_value(headers: Mapping[str, str], name: str) -> str: ...
def _parse_response(body: bytes, content_type: str, response_type: str) -> Any: ...
def _validate_response_type(response_type: str) -> ResponseType: ...
def _api_error_class(status: int) -> type[CrawloraError]: ...
def _run_before_request(hooks: list[Any], ctx: dict[str, Any]) -> None: ...
def _run_after_response(hooks: list[Any], operation_id: Any, status: int, headers: Mapping[str, str], body: Any) -> Any: ...
def _allowed_params(operation_id: str) -> set[str]: ...

from typing import BinaryIO

class AsyncCrawloraClient:
    def __init__(self, **kwargs: Any) -> None: ...
    async def aclose(self) -> None: ...
    async def __aenter__(self) -> AsyncCrawloraClient: ...
    async def __aexit__(self, *exc: Any) -> None: ...
    async def request(self, operation_id: str, params: Mapping[str, Any] | None = ..., *, response_type: ResponseType = ..., timeout: float | None = ..., headers: Mapping[str, str] | None = ..., retries: int | None = ..., retry_predicate: Callable[[int, BaseException | None], bool] | None = ...) -> Any: ...

class Formula1Client(CrawloraClient):
    def __enter__(self) -> Formula1Client: ...
    @overload
    def driver(self, **params: Unpack[Formula1DriverStreamParams]) -> BinaryIO: ...
    @overload
    def driver(self, **params: Unpack[Formula1DriverTextResponseParams]) -> str: ...
    @overload
    def driver(self, **params: Unpack[Formula1DriverDefaultParams]) -> Formula1DriverResponse: ...
    @overload
    def driver_grid(self, **params: Unpack[Formula1DriverGridStreamParams]) -> BinaryIO: ...
    @overload
    def driver_grid(self, **params: Unpack[Formula1DriverGridTextResponseParams]) -> str: ...
    @overload
    def driver_grid(self, **params: Unpack[Formula1DriverGridDefaultParams]) -> Formula1DriverGridResponse: ...
    @overload
    def driver_season_results(self, **params: Unpack[Formula1DriverSeasonResultsStreamParams]) -> BinaryIO: ...
    @overload
    def driver_season_results(self, **params: Unpack[Formula1DriverSeasonResultsTextResponseParams]) -> str: ...
    @overload
    def driver_season_results(self, **params: Unpack[Formula1DriverSeasonResultsDefaultParams]) -> Formula1DriverSeasonResultsResponse: ...
    @overload
    def driver_standings(self, **params: Unpack[Formula1DriverStandingsStreamParams]) -> BinaryIO: ...
    @overload
    def driver_standings(self, **params: Unpack[Formula1DriverStandingsTextResponseParams]) -> str: ...
    @overload
    def driver_standings(self, **params: Unpack[Formula1DriverStandingsDefaultParams]) -> Formula1DriverStandingsResponse: ...
    @overload
    def fantasy_circuits(self, **params: Unpack[Formula1FantasyCircuitsStreamParams]) -> BinaryIO: ...
    @overload
    def fantasy_circuits(self, **params: Unpack[Formula1FantasyCircuitsTextResponseParams]) -> str: ...
    @overload
    def fantasy_circuits(self, **params: Unpack[Formula1FantasyCircuitsDefaultParams]) -> Formula1FantasyCircuitsResponse: ...
    @overload
    def fantasy_player_stats(self, **params: Unpack[Formula1FantasyPlayerStatsStreamParams]) -> BinaryIO: ...
    @overload
    def fantasy_player_stats(self, **params: Unpack[Formula1FantasyPlayerStatsTextResponseParams]) -> str: ...
    @overload
    def fantasy_player_stats(self, **params: Unpack[Formula1FantasyPlayerStatsDefaultParams]) -> Formula1FantasyPlayerStatsResponse: ...
    @overload
    def fantasy_players(self, **params: Unpack[Formula1FantasyPlayersStreamParams]) -> BinaryIO: ...
    @overload
    def fantasy_players(self, **params: Unpack[Formula1FantasyPlayersTextResponseParams]) -> str: ...
    @overload
    def fantasy_players(self, **params: Unpack[Formula1FantasyPlayersDefaultParams]) -> Formula1FantasyPlayersResponse: ...
    @overload
    def fantasy_reference(self, **params: Unpack[Formula1FantasyReferenceStreamParams]) -> BinaryIO: ...
    @overload
    def fantasy_reference(self, **params: Unpack[Formula1FantasyReferenceTextResponseParams]) -> str: ...
    @overload
    def fantasy_reference(self, **params: Unpack[Formula1FantasyReferenceDefaultParams]) -> Formula1FantasyReferenceResponse: ...
    @overload
    def fantasy_schedule(self, **params: Unpack[Formula1FantasyScheduleStreamParams]) -> BinaryIO: ...
    @overload
    def fantasy_schedule(self, **params: Unpack[Formula1FantasyScheduleTextResponseParams]) -> str: ...
    @overload
    def fantasy_schedule(self, **params: Unpack[Formula1FantasyScheduleDefaultParams]) -> Formula1FantasyScheduleResponse: ...
    @overload
    def fantasy_translations(self, **params: Unpack[Formula1FantasyTranslationsStreamParams]) -> BinaryIO: ...
    @overload
    def fantasy_translations(self, **params: Unpack[Formula1FantasyTranslationsTextResponseParams]) -> str: ...
    @overload
    def fantasy_translations(self, **params: Unpack[Formula1FantasyTranslationsDefaultParams]) -> Formula1FantasyTranslationsResponse: ...
    @overload
    def filters(self, **params: Unpack[Formula1FiltersStreamParams]) -> BinaryIO: ...
    @overload
    def filters(self, **params: Unpack[Formula1FiltersTextResponseParams]) -> str: ...
    @overload
    def filters(self, **params: Unpack[Formula1FiltersDefaultParams]) -> Formula1FiltersResponse: ...
    @overload
    def json_awards(self, **params: Unpack[Formula1JsonAwardsStreamParams]) -> BinaryIO: ...
    @overload
    def json_awards(self, **params: Unpack[Formula1JsonAwardsTextResponseParams]) -> str: ...
    @overload
    def json_awards(self, **params: Unpack[Formula1JsonAwardsDefaultParams]) -> Formula1JsonAwardsResponse: ...
    @overload
    def json_constructors(self, **params: Unpack[Formula1JsonConstructorsStreamParams]) -> BinaryIO: ...
    @overload
    def json_constructors(self, **params: Unpack[Formula1JsonConstructorsTextResponseParams]) -> str: ...
    @overload
    def json_constructors(self, **params: Unpack[Formula1JsonConstructorsDefaultParams]) -> Formula1JsonConstructorsResponse: ...
    @overload
    def json_driver_assembly(self, **params: Unpack[Formula1JsonDriverAssemblyStreamParams]) -> BinaryIO: ...
    @overload
    def json_driver_assembly(self, **params: Unpack[Formula1JsonDriverAssemblyTextResponseParams]) -> str: ...
    @overload
    def json_driver_assembly(self, **params: Unpack[Formula1JsonDriverAssemblyDefaultParams]) -> Formula1JsonDriverAssemblyResponse: ...
    @overload
    def json_drivers(self, **params: Unpack[Formula1JsonDriversStreamParams]) -> BinaryIO: ...
    @overload
    def json_drivers(self, **params: Unpack[Formula1JsonDriversTextResponseParams]) -> str: ...
    @overload
    def json_drivers(self, **params: Unpack[Formula1JsonDriversDefaultParams]) -> Formula1JsonDriversResponse: ...
    @overload
    def json_editorial(self, **params: Unpack[Formula1JsonEditorialStreamParams]) -> BinaryIO: ...
    @overload
    def json_editorial(self, **params: Unpack[Formula1JsonEditorialTextResponseParams]) -> str: ...
    @overload
    def json_editorial(self, **params: Unpack[Formula1JsonEditorialDefaultParams]) -> Formula1JsonEditorialResponse: ...
    @overload
    def json_event_tracker(self, **params: Unpack[Formula1JsonEventTrackerStreamParams]) -> BinaryIO: ...
    @overload
    def json_event_tracker(self, **params: Unpack[Formula1JsonEventTrackerTextResponseParams]) -> str: ...
    @overload
    def json_event_tracker(self, **params: Unpack[Formula1JsonEventTrackerDefaultParams]) -> Formula1JsonEventTrackerResponse: ...
    @overload
    def json_meeting_datasets(self, **params: Unpack[Formula1JsonMeetingDatasetsStreamParams]) -> BinaryIO: ...
    @overload
    def json_meeting_datasets(self, **params: Unpack[Formula1JsonMeetingDatasetsTextResponseParams]) -> str: ...
    @overload
    def json_meeting_datasets(self, **params: Unpack[Formula1JsonMeetingDatasetsDefaultParams]) -> Formula1JsonMeetingDatasetsResponse: ...
    @overload
    def json_meetings(self, **params: Unpack[Formula1JsonMeetingsStreamParams]) -> BinaryIO: ...
    @overload
    def json_meetings(self, **params: Unpack[Formula1JsonMeetingsTextResponseParams]) -> str: ...
    @overload
    def json_meetings(self, **params: Unpack[Formula1JsonMeetingsDefaultParams]) -> Formula1JsonMeetingsResponse: ...
    @overload
    def json_race_assembly(self, **params: Unpack[Formula1JsonRaceAssemblyStreamParams]) -> BinaryIO: ...
    @overload
    def json_race_assembly(self, **params: Unpack[Formula1JsonRaceAssemblyTextResponseParams]) -> str: ...
    @overload
    def json_race_assembly(self, **params: Unpack[Formula1JsonRaceAssemblyDefaultParams]) -> Formula1JsonRaceAssemblyResponse: ...
    @overload
    def json_results(self, **params: Unpack[Formula1JsonResultsStreamParams]) -> BinaryIO: ...
    @overload
    def json_results(self, **params: Unpack[Formula1JsonResultsTextResponseParams]) -> str: ...
    @overload
    def json_results(self, **params: Unpack[Formula1JsonResultsDefaultParams]) -> Formula1JsonResultsResponse: ...
    @overload
    def json_season_award(self, **params: Unpack[Formula1JsonSeasonAwardStreamParams]) -> BinaryIO: ...
    @overload
    def json_season_award(self, **params: Unpack[Formula1JsonSeasonAwardTextResponseParams]) -> str: ...
    @overload
    def json_season_award(self, **params: Unpack[Formula1JsonSeasonAwardDefaultParams]) -> Formula1JsonSeasonAwardResponse: ...
    @overload
    def json_team_assembly(self, **params: Unpack[Formula1JsonTeamAssemblyStreamParams]) -> BinaryIO: ...
    @overload
    def json_team_assembly(self, **params: Unpack[Formula1JsonTeamAssemblyTextResponseParams]) -> str: ...
    @overload
    def json_team_assembly(self, **params: Unpack[Formula1JsonTeamAssemblyDefaultParams]) -> Formula1JsonTeamAssemblyResponse: ...
    @overload
    def meetings(self, **params: Unpack[Formula1MeetingsStreamParams]) -> BinaryIO: ...
    @overload
    def meetings(self, **params: Unpack[Formula1MeetingsTextResponseParams]) -> str: ...
    @overload
    def meetings(self, **params: Unpack[Formula1MeetingsDefaultParams]) -> Formula1MeetingsResponse: ...
    @overload
    def race_calendar(self, **params: Unpack[Formula1RaceCalendarStreamParams]) -> BinaryIO: ...
    @overload
    def race_calendar(self, **params: Unpack[Formula1RaceCalendarTextResponseParams]) -> str: ...
    @overload
    def race_calendar(self, **params: Unpack[Formula1RaceCalendarDefaultParams]) -> Formula1RaceCalendarResponse: ...
    @overload
    def race_hub(self, **params: Unpack[Formula1RaceHubStreamParams]) -> BinaryIO: ...
    @overload
    def race_hub(self, **params: Unpack[Formula1RaceHubTextResponseParams]) -> str: ...
    @overload
    def race_hub(self, **params: Unpack[Formula1RaceHubDefaultParams]) -> Formula1RaceHubResponse: ...
    @overload
    def season_awards(self, **params: Unpack[Formula1SeasonAwardsStreamParams]) -> BinaryIO: ...
    @overload
    def season_awards(self, **params: Unpack[Formula1SeasonAwardsTextResponseParams]) -> str: ...
    @overload
    def season_awards(self, **params: Unpack[Formula1SeasonAwardsDefaultParams]) -> Formula1SeasonAwardsResponse: ...
    @overload
    def season_results(self, **params: Unpack[Formula1SeasonResultsStreamParams]) -> BinaryIO: ...
    @overload
    def season_results(self, **params: Unpack[Formula1SeasonResultsTextResponseParams]) -> str: ...
    @overload
    def season_results(self, **params: Unpack[Formula1SeasonResultsDefaultParams]) -> Formula1SeasonResultsResponse: ...
    @overload
    def seasons(self, **params: Unpack[Formula1SeasonsStreamParams]) -> BinaryIO: ...
    @overload
    def seasons(self, **params: Unpack[Formula1SeasonsTextResponseParams]) -> str: ...
    @overload
    def seasons(self, **params: Unpack[Formula1SeasonsDefaultParams]) -> Formula1SeasonsResponse: ...
    @overload
    def session_results(self, **params: Unpack[Formula1SessionResultsStreamParams]) -> BinaryIO: ...
    @overload
    def session_results(self, **params: Unpack[Formula1SessionResultsTextResponseParams]) -> str: ...
    @overload
    def session_results(self, **params: Unpack[Formula1SessionResultsDefaultParams]) -> Formula1SessionResultsResponse: ...
    @overload
    def team(self, **params: Unpack[Formula1TeamStreamParams]) -> BinaryIO: ...
    @overload
    def team(self, **params: Unpack[Formula1TeamTextResponseParams]) -> str: ...
    @overload
    def team(self, **params: Unpack[Formula1TeamDefaultParams]) -> Formula1TeamResponse: ...
    @overload
    def team_grid(self, **params: Unpack[Formula1TeamGridStreamParams]) -> BinaryIO: ...
    @overload
    def team_grid(self, **params: Unpack[Formula1TeamGridTextResponseParams]) -> str: ...
    @overload
    def team_grid(self, **params: Unpack[Formula1TeamGridDefaultParams]) -> Formula1TeamGridResponse: ...
    @overload
    def team_season_results(self, **params: Unpack[Formula1TeamSeasonResultsStreamParams]) -> BinaryIO: ...
    @overload
    def team_season_results(self, **params: Unpack[Formula1TeamSeasonResultsTextResponseParams]) -> str: ...
    @overload
    def team_season_results(self, **params: Unpack[Formula1TeamSeasonResultsDefaultParams]) -> Formula1TeamSeasonResultsResponse: ...
    @overload
    def team_standings(self, **params: Unpack[Formula1TeamStandingsStreamParams]) -> BinaryIO: ...
    @overload
    def team_standings(self, **params: Unpack[Formula1TeamStandingsTextResponseParams]) -> str: ...
    @overload
    def team_standings(self, **params: Unpack[Formula1TeamStandingsDefaultParams]) -> Formula1TeamStandingsResponse: ...

class AsyncFormula1Client(AsyncCrawloraClient):
    async def __aenter__(self) -> AsyncFormula1Client: ...
    formula1: _AsyncFormula1Group
    @overload
    async def driver(self, **params: Unpack[Formula1DriverStreamParams]) -> BinaryIO: ...
    @overload
    async def driver(self, **params: Unpack[Formula1DriverTextResponseParams]) -> str: ...
    @overload
    async def driver(self, **params: Unpack[Formula1DriverDefaultParams]) -> Formula1DriverResponse: ...
    @overload
    async def driver_grid(self, **params: Unpack[Formula1DriverGridStreamParams]) -> BinaryIO: ...
    @overload
    async def driver_grid(self, **params: Unpack[Formula1DriverGridTextResponseParams]) -> str: ...
    @overload
    async def driver_grid(self, **params: Unpack[Formula1DriverGridDefaultParams]) -> Formula1DriverGridResponse: ...
    @overload
    async def driver_season_results(self, **params: Unpack[Formula1DriverSeasonResultsStreamParams]) -> BinaryIO: ...
    @overload
    async def driver_season_results(self, **params: Unpack[Formula1DriverSeasonResultsTextResponseParams]) -> str: ...
    @overload
    async def driver_season_results(self, **params: Unpack[Formula1DriverSeasonResultsDefaultParams]) -> Formula1DriverSeasonResultsResponse: ...
    @overload
    async def driver_standings(self, **params: Unpack[Formula1DriverStandingsStreamParams]) -> BinaryIO: ...
    @overload
    async def driver_standings(self, **params: Unpack[Formula1DriverStandingsTextResponseParams]) -> str: ...
    @overload
    async def driver_standings(self, **params: Unpack[Formula1DriverStandingsDefaultParams]) -> Formula1DriverStandingsResponse: ...
    @overload
    async def fantasy_circuits(self, **params: Unpack[Formula1FantasyCircuitsStreamParams]) -> BinaryIO: ...
    @overload
    async def fantasy_circuits(self, **params: Unpack[Formula1FantasyCircuitsTextResponseParams]) -> str: ...
    @overload
    async def fantasy_circuits(self, **params: Unpack[Formula1FantasyCircuitsDefaultParams]) -> Formula1FantasyCircuitsResponse: ...
    @overload
    async def fantasy_player_stats(self, **params: Unpack[Formula1FantasyPlayerStatsStreamParams]) -> BinaryIO: ...
    @overload
    async def fantasy_player_stats(self, **params: Unpack[Formula1FantasyPlayerStatsTextResponseParams]) -> str: ...
    @overload
    async def fantasy_player_stats(self, **params: Unpack[Formula1FantasyPlayerStatsDefaultParams]) -> Formula1FantasyPlayerStatsResponse: ...
    @overload
    async def fantasy_players(self, **params: Unpack[Formula1FantasyPlayersStreamParams]) -> BinaryIO: ...
    @overload
    async def fantasy_players(self, **params: Unpack[Formula1FantasyPlayersTextResponseParams]) -> str: ...
    @overload
    async def fantasy_players(self, **params: Unpack[Formula1FantasyPlayersDefaultParams]) -> Formula1FantasyPlayersResponse: ...
    @overload
    async def fantasy_reference(self, **params: Unpack[Formula1FantasyReferenceStreamParams]) -> BinaryIO: ...
    @overload
    async def fantasy_reference(self, **params: Unpack[Formula1FantasyReferenceTextResponseParams]) -> str: ...
    @overload
    async def fantasy_reference(self, **params: Unpack[Formula1FantasyReferenceDefaultParams]) -> Formula1FantasyReferenceResponse: ...
    @overload
    async def fantasy_schedule(self, **params: Unpack[Formula1FantasyScheduleStreamParams]) -> BinaryIO: ...
    @overload
    async def fantasy_schedule(self, **params: Unpack[Formula1FantasyScheduleTextResponseParams]) -> str: ...
    @overload
    async def fantasy_schedule(self, **params: Unpack[Formula1FantasyScheduleDefaultParams]) -> Formula1FantasyScheduleResponse: ...
    @overload
    async def fantasy_translations(self, **params: Unpack[Formula1FantasyTranslationsStreamParams]) -> BinaryIO: ...
    @overload
    async def fantasy_translations(self, **params: Unpack[Formula1FantasyTranslationsTextResponseParams]) -> str: ...
    @overload
    async def fantasy_translations(self, **params: Unpack[Formula1FantasyTranslationsDefaultParams]) -> Formula1FantasyTranslationsResponse: ...
    @overload
    async def filters(self, **params: Unpack[Formula1FiltersStreamParams]) -> BinaryIO: ...
    @overload
    async def filters(self, **params: Unpack[Formula1FiltersTextResponseParams]) -> str: ...
    @overload
    async def filters(self, **params: Unpack[Formula1FiltersDefaultParams]) -> Formula1FiltersResponse: ...
    @overload
    async def json_awards(self, **params: Unpack[Formula1JsonAwardsStreamParams]) -> BinaryIO: ...
    @overload
    async def json_awards(self, **params: Unpack[Formula1JsonAwardsTextResponseParams]) -> str: ...
    @overload
    async def json_awards(self, **params: Unpack[Formula1JsonAwardsDefaultParams]) -> Formula1JsonAwardsResponse: ...
    @overload
    async def json_constructors(self, **params: Unpack[Formula1JsonConstructorsStreamParams]) -> BinaryIO: ...
    @overload
    async def json_constructors(self, **params: Unpack[Formula1JsonConstructorsTextResponseParams]) -> str: ...
    @overload
    async def json_constructors(self, **params: Unpack[Formula1JsonConstructorsDefaultParams]) -> Formula1JsonConstructorsResponse: ...
    @overload
    async def json_driver_assembly(self, **params: Unpack[Formula1JsonDriverAssemblyStreamParams]) -> BinaryIO: ...
    @overload
    async def json_driver_assembly(self, **params: Unpack[Formula1JsonDriverAssemblyTextResponseParams]) -> str: ...
    @overload
    async def json_driver_assembly(self, **params: Unpack[Formula1JsonDriverAssemblyDefaultParams]) -> Formula1JsonDriverAssemblyResponse: ...
    @overload
    async def json_drivers(self, **params: Unpack[Formula1JsonDriversStreamParams]) -> BinaryIO: ...
    @overload
    async def json_drivers(self, **params: Unpack[Formula1JsonDriversTextResponseParams]) -> str: ...
    @overload
    async def json_drivers(self, **params: Unpack[Formula1JsonDriversDefaultParams]) -> Formula1JsonDriversResponse: ...
    @overload
    async def json_editorial(self, **params: Unpack[Formula1JsonEditorialStreamParams]) -> BinaryIO: ...
    @overload
    async def json_editorial(self, **params: Unpack[Formula1JsonEditorialTextResponseParams]) -> str: ...
    @overload
    async def json_editorial(self, **params: Unpack[Formula1JsonEditorialDefaultParams]) -> Formula1JsonEditorialResponse: ...
    @overload
    async def json_event_tracker(self, **params: Unpack[Formula1JsonEventTrackerStreamParams]) -> BinaryIO: ...
    @overload
    async def json_event_tracker(self, **params: Unpack[Formula1JsonEventTrackerTextResponseParams]) -> str: ...
    @overload
    async def json_event_tracker(self, **params: Unpack[Formula1JsonEventTrackerDefaultParams]) -> Formula1JsonEventTrackerResponse: ...
    @overload
    async def json_meeting_datasets(self, **params: Unpack[Formula1JsonMeetingDatasetsStreamParams]) -> BinaryIO: ...
    @overload
    async def json_meeting_datasets(self, **params: Unpack[Formula1JsonMeetingDatasetsTextResponseParams]) -> str: ...
    @overload
    async def json_meeting_datasets(self, **params: Unpack[Formula1JsonMeetingDatasetsDefaultParams]) -> Formula1JsonMeetingDatasetsResponse: ...
    @overload
    async def json_meetings(self, **params: Unpack[Formula1JsonMeetingsStreamParams]) -> BinaryIO: ...
    @overload
    async def json_meetings(self, **params: Unpack[Formula1JsonMeetingsTextResponseParams]) -> str: ...
    @overload
    async def json_meetings(self, **params: Unpack[Formula1JsonMeetingsDefaultParams]) -> Formula1JsonMeetingsResponse: ...
    @overload
    async def json_race_assembly(self, **params: Unpack[Formula1JsonRaceAssemblyStreamParams]) -> BinaryIO: ...
    @overload
    async def json_race_assembly(self, **params: Unpack[Formula1JsonRaceAssemblyTextResponseParams]) -> str: ...
    @overload
    async def json_race_assembly(self, **params: Unpack[Formula1JsonRaceAssemblyDefaultParams]) -> Formula1JsonRaceAssemblyResponse: ...
    @overload
    async def json_results(self, **params: Unpack[Formula1JsonResultsStreamParams]) -> BinaryIO: ...
    @overload
    async def json_results(self, **params: Unpack[Formula1JsonResultsTextResponseParams]) -> str: ...
    @overload
    async def json_results(self, **params: Unpack[Formula1JsonResultsDefaultParams]) -> Formula1JsonResultsResponse: ...
    @overload
    async def json_season_award(self, **params: Unpack[Formula1JsonSeasonAwardStreamParams]) -> BinaryIO: ...
    @overload
    async def json_season_award(self, **params: Unpack[Formula1JsonSeasonAwardTextResponseParams]) -> str: ...
    @overload
    async def json_season_award(self, **params: Unpack[Formula1JsonSeasonAwardDefaultParams]) -> Formula1JsonSeasonAwardResponse: ...
    @overload
    async def json_team_assembly(self, **params: Unpack[Formula1JsonTeamAssemblyStreamParams]) -> BinaryIO: ...
    @overload
    async def json_team_assembly(self, **params: Unpack[Formula1JsonTeamAssemblyTextResponseParams]) -> str: ...
    @overload
    async def json_team_assembly(self, **params: Unpack[Formula1JsonTeamAssemblyDefaultParams]) -> Formula1JsonTeamAssemblyResponse: ...
    @overload
    async def meetings(self, **params: Unpack[Formula1MeetingsStreamParams]) -> BinaryIO: ...
    @overload
    async def meetings(self, **params: Unpack[Formula1MeetingsTextResponseParams]) -> str: ...
    @overload
    async def meetings(self, **params: Unpack[Formula1MeetingsDefaultParams]) -> Formula1MeetingsResponse: ...
    @overload
    async def race_calendar(self, **params: Unpack[Formula1RaceCalendarStreamParams]) -> BinaryIO: ...
    @overload
    async def race_calendar(self, **params: Unpack[Formula1RaceCalendarTextResponseParams]) -> str: ...
    @overload
    async def race_calendar(self, **params: Unpack[Formula1RaceCalendarDefaultParams]) -> Formula1RaceCalendarResponse: ...
    @overload
    async def race_hub(self, **params: Unpack[Formula1RaceHubStreamParams]) -> BinaryIO: ...
    @overload
    async def race_hub(self, **params: Unpack[Formula1RaceHubTextResponseParams]) -> str: ...
    @overload
    async def race_hub(self, **params: Unpack[Formula1RaceHubDefaultParams]) -> Formula1RaceHubResponse: ...
    @overload
    async def season_awards(self, **params: Unpack[Formula1SeasonAwardsStreamParams]) -> BinaryIO: ...
    @overload
    async def season_awards(self, **params: Unpack[Formula1SeasonAwardsTextResponseParams]) -> str: ...
    @overload
    async def season_awards(self, **params: Unpack[Formula1SeasonAwardsDefaultParams]) -> Formula1SeasonAwardsResponse: ...
    @overload
    async def season_results(self, **params: Unpack[Formula1SeasonResultsStreamParams]) -> BinaryIO: ...
    @overload
    async def season_results(self, **params: Unpack[Formula1SeasonResultsTextResponseParams]) -> str: ...
    @overload
    async def season_results(self, **params: Unpack[Formula1SeasonResultsDefaultParams]) -> Formula1SeasonResultsResponse: ...
    @overload
    async def seasons(self, **params: Unpack[Formula1SeasonsStreamParams]) -> BinaryIO: ...
    @overload
    async def seasons(self, **params: Unpack[Formula1SeasonsTextResponseParams]) -> str: ...
    @overload
    async def seasons(self, **params: Unpack[Formula1SeasonsDefaultParams]) -> Formula1SeasonsResponse: ...
    @overload
    async def session_results(self, **params: Unpack[Formula1SessionResultsStreamParams]) -> BinaryIO: ...
    @overload
    async def session_results(self, **params: Unpack[Formula1SessionResultsTextResponseParams]) -> str: ...
    @overload
    async def session_results(self, **params: Unpack[Formula1SessionResultsDefaultParams]) -> Formula1SessionResultsResponse: ...
    @overload
    async def team(self, **params: Unpack[Formula1TeamStreamParams]) -> BinaryIO: ...
    @overload
    async def team(self, **params: Unpack[Formula1TeamTextResponseParams]) -> str: ...
    @overload
    async def team(self, **params: Unpack[Formula1TeamDefaultParams]) -> Formula1TeamResponse: ...
    @overload
    async def team_grid(self, **params: Unpack[Formula1TeamGridStreamParams]) -> BinaryIO: ...
    @overload
    async def team_grid(self, **params: Unpack[Formula1TeamGridTextResponseParams]) -> str: ...
    @overload
    async def team_grid(self, **params: Unpack[Formula1TeamGridDefaultParams]) -> Formula1TeamGridResponse: ...
    @overload
    async def team_season_results(self, **params: Unpack[Formula1TeamSeasonResultsStreamParams]) -> BinaryIO: ...
    @overload
    async def team_season_results(self, **params: Unpack[Formula1TeamSeasonResultsTextResponseParams]) -> str: ...
    @overload
    async def team_season_results(self, **params: Unpack[Formula1TeamSeasonResultsDefaultParams]) -> Formula1TeamSeasonResultsResponse: ...
    @overload
    async def team_standings(self, **params: Unpack[Formula1TeamStandingsStreamParams]) -> BinaryIO: ...
    @overload
    async def team_standings(self, **params: Unpack[Formula1TeamStandingsTextResponseParams]) -> str: ...
    @overload
    async def team_standings(self, **params: Unpack[Formula1TeamStandingsDefaultParams]) -> Formula1TeamStandingsResponse: ...

class _AsyncFormula1Group:
    @overload
    async def driver(self, **params: Unpack[Formula1DriverStreamParams]) -> BinaryIO: ...
    @overload
    async def driver(self, **params: Unpack[Formula1DriverTextResponseParams]) -> str: ...
    @overload
    async def driver(self, **params: Unpack[Formula1DriverDefaultParams]) -> Formula1DriverResponse: ...
    @overload
    async def driver_grid(self, **params: Unpack[Formula1DriverGridStreamParams]) -> BinaryIO: ...
    @overload
    async def driver_grid(self, **params: Unpack[Formula1DriverGridTextResponseParams]) -> str: ...
    @overload
    async def driver_grid(self, **params: Unpack[Formula1DriverGridDefaultParams]) -> Formula1DriverGridResponse: ...
    @overload
    async def driver_season_results(self, **params: Unpack[Formula1DriverSeasonResultsStreamParams]) -> BinaryIO: ...
    @overload
    async def driver_season_results(self, **params: Unpack[Formula1DriverSeasonResultsTextResponseParams]) -> str: ...
    @overload
    async def driver_season_results(self, **params: Unpack[Formula1DriverSeasonResultsDefaultParams]) -> Formula1DriverSeasonResultsResponse: ...
    @overload
    async def driver_standings(self, **params: Unpack[Formula1DriverStandingsStreamParams]) -> BinaryIO: ...
    @overload
    async def driver_standings(self, **params: Unpack[Formula1DriverStandingsTextResponseParams]) -> str: ...
    @overload
    async def driver_standings(self, **params: Unpack[Formula1DriverStandingsDefaultParams]) -> Formula1DriverStandingsResponse: ...
    @overload
    async def fantasy_circuits(self, **params: Unpack[Formula1FantasyCircuitsStreamParams]) -> BinaryIO: ...
    @overload
    async def fantasy_circuits(self, **params: Unpack[Formula1FantasyCircuitsTextResponseParams]) -> str: ...
    @overload
    async def fantasy_circuits(self, **params: Unpack[Formula1FantasyCircuitsDefaultParams]) -> Formula1FantasyCircuitsResponse: ...
    @overload
    async def fantasy_player_stats(self, **params: Unpack[Formula1FantasyPlayerStatsStreamParams]) -> BinaryIO: ...
    @overload
    async def fantasy_player_stats(self, **params: Unpack[Formula1FantasyPlayerStatsTextResponseParams]) -> str: ...
    @overload
    async def fantasy_player_stats(self, **params: Unpack[Formula1FantasyPlayerStatsDefaultParams]) -> Formula1FantasyPlayerStatsResponse: ...
    @overload
    async def fantasy_players(self, **params: Unpack[Formula1FantasyPlayersStreamParams]) -> BinaryIO: ...
    @overload
    async def fantasy_players(self, **params: Unpack[Formula1FantasyPlayersTextResponseParams]) -> str: ...
    @overload
    async def fantasy_players(self, **params: Unpack[Formula1FantasyPlayersDefaultParams]) -> Formula1FantasyPlayersResponse: ...
    @overload
    async def fantasy_reference(self, **params: Unpack[Formula1FantasyReferenceStreamParams]) -> BinaryIO: ...
    @overload
    async def fantasy_reference(self, **params: Unpack[Formula1FantasyReferenceTextResponseParams]) -> str: ...
    @overload
    async def fantasy_reference(self, **params: Unpack[Formula1FantasyReferenceDefaultParams]) -> Formula1FantasyReferenceResponse: ...
    @overload
    async def fantasy_schedule(self, **params: Unpack[Formula1FantasyScheduleStreamParams]) -> BinaryIO: ...
    @overload
    async def fantasy_schedule(self, **params: Unpack[Formula1FantasyScheduleTextResponseParams]) -> str: ...
    @overload
    async def fantasy_schedule(self, **params: Unpack[Formula1FantasyScheduleDefaultParams]) -> Formula1FantasyScheduleResponse: ...
    @overload
    async def fantasy_translations(self, **params: Unpack[Formula1FantasyTranslationsStreamParams]) -> BinaryIO: ...
    @overload
    async def fantasy_translations(self, **params: Unpack[Formula1FantasyTranslationsTextResponseParams]) -> str: ...
    @overload
    async def fantasy_translations(self, **params: Unpack[Formula1FantasyTranslationsDefaultParams]) -> Formula1FantasyTranslationsResponse: ...
    @overload
    async def filters(self, **params: Unpack[Formula1FiltersStreamParams]) -> BinaryIO: ...
    @overload
    async def filters(self, **params: Unpack[Formula1FiltersTextResponseParams]) -> str: ...
    @overload
    async def filters(self, **params: Unpack[Formula1FiltersDefaultParams]) -> Formula1FiltersResponse: ...
    @overload
    async def json_awards(self, **params: Unpack[Formula1JsonAwardsStreamParams]) -> BinaryIO: ...
    @overload
    async def json_awards(self, **params: Unpack[Formula1JsonAwardsTextResponseParams]) -> str: ...
    @overload
    async def json_awards(self, **params: Unpack[Formula1JsonAwardsDefaultParams]) -> Formula1JsonAwardsResponse: ...
    @overload
    async def json_constructors(self, **params: Unpack[Formula1JsonConstructorsStreamParams]) -> BinaryIO: ...
    @overload
    async def json_constructors(self, **params: Unpack[Formula1JsonConstructorsTextResponseParams]) -> str: ...
    @overload
    async def json_constructors(self, **params: Unpack[Formula1JsonConstructorsDefaultParams]) -> Formula1JsonConstructorsResponse: ...
    @overload
    async def json_driver_assembly(self, **params: Unpack[Formula1JsonDriverAssemblyStreamParams]) -> BinaryIO: ...
    @overload
    async def json_driver_assembly(self, **params: Unpack[Formula1JsonDriverAssemblyTextResponseParams]) -> str: ...
    @overload
    async def json_driver_assembly(self, **params: Unpack[Formula1JsonDriverAssemblyDefaultParams]) -> Formula1JsonDriverAssemblyResponse: ...
    @overload
    async def json_drivers(self, **params: Unpack[Formula1JsonDriversStreamParams]) -> BinaryIO: ...
    @overload
    async def json_drivers(self, **params: Unpack[Formula1JsonDriversTextResponseParams]) -> str: ...
    @overload
    async def json_drivers(self, **params: Unpack[Formula1JsonDriversDefaultParams]) -> Formula1JsonDriversResponse: ...
    @overload
    async def json_editorial(self, **params: Unpack[Formula1JsonEditorialStreamParams]) -> BinaryIO: ...
    @overload
    async def json_editorial(self, **params: Unpack[Formula1JsonEditorialTextResponseParams]) -> str: ...
    @overload
    async def json_editorial(self, **params: Unpack[Formula1JsonEditorialDefaultParams]) -> Formula1JsonEditorialResponse: ...
    @overload
    async def json_event_tracker(self, **params: Unpack[Formula1JsonEventTrackerStreamParams]) -> BinaryIO: ...
    @overload
    async def json_event_tracker(self, **params: Unpack[Formula1JsonEventTrackerTextResponseParams]) -> str: ...
    @overload
    async def json_event_tracker(self, **params: Unpack[Formula1JsonEventTrackerDefaultParams]) -> Formula1JsonEventTrackerResponse: ...
    @overload
    async def json_meeting_datasets(self, **params: Unpack[Formula1JsonMeetingDatasetsStreamParams]) -> BinaryIO: ...
    @overload
    async def json_meeting_datasets(self, **params: Unpack[Formula1JsonMeetingDatasetsTextResponseParams]) -> str: ...
    @overload
    async def json_meeting_datasets(self, **params: Unpack[Formula1JsonMeetingDatasetsDefaultParams]) -> Formula1JsonMeetingDatasetsResponse: ...
    @overload
    async def json_meetings(self, **params: Unpack[Formula1JsonMeetingsStreamParams]) -> BinaryIO: ...
    @overload
    async def json_meetings(self, **params: Unpack[Formula1JsonMeetingsTextResponseParams]) -> str: ...
    @overload
    async def json_meetings(self, **params: Unpack[Formula1JsonMeetingsDefaultParams]) -> Formula1JsonMeetingsResponse: ...
    @overload
    async def json_race_assembly(self, **params: Unpack[Formula1JsonRaceAssemblyStreamParams]) -> BinaryIO: ...
    @overload
    async def json_race_assembly(self, **params: Unpack[Formula1JsonRaceAssemblyTextResponseParams]) -> str: ...
    @overload
    async def json_race_assembly(self, **params: Unpack[Formula1JsonRaceAssemblyDefaultParams]) -> Formula1JsonRaceAssemblyResponse: ...
    @overload
    async def json_results(self, **params: Unpack[Formula1JsonResultsStreamParams]) -> BinaryIO: ...
    @overload
    async def json_results(self, **params: Unpack[Formula1JsonResultsTextResponseParams]) -> str: ...
    @overload
    async def json_results(self, **params: Unpack[Formula1JsonResultsDefaultParams]) -> Formula1JsonResultsResponse: ...
    @overload
    async def json_season_award(self, **params: Unpack[Formula1JsonSeasonAwardStreamParams]) -> BinaryIO: ...
    @overload
    async def json_season_award(self, **params: Unpack[Formula1JsonSeasonAwardTextResponseParams]) -> str: ...
    @overload
    async def json_season_award(self, **params: Unpack[Formula1JsonSeasonAwardDefaultParams]) -> Formula1JsonSeasonAwardResponse: ...
    @overload
    async def json_team_assembly(self, **params: Unpack[Formula1JsonTeamAssemblyStreamParams]) -> BinaryIO: ...
    @overload
    async def json_team_assembly(self, **params: Unpack[Formula1JsonTeamAssemblyTextResponseParams]) -> str: ...
    @overload
    async def json_team_assembly(self, **params: Unpack[Formula1JsonTeamAssemblyDefaultParams]) -> Formula1JsonTeamAssemblyResponse: ...
    @overload
    async def meetings(self, **params: Unpack[Formula1MeetingsStreamParams]) -> BinaryIO: ...
    @overload
    async def meetings(self, **params: Unpack[Formula1MeetingsTextResponseParams]) -> str: ...
    @overload
    async def meetings(self, **params: Unpack[Formula1MeetingsDefaultParams]) -> Formula1MeetingsResponse: ...
    @overload
    async def race_calendar(self, **params: Unpack[Formula1RaceCalendarStreamParams]) -> BinaryIO: ...
    @overload
    async def race_calendar(self, **params: Unpack[Formula1RaceCalendarTextResponseParams]) -> str: ...
    @overload
    async def race_calendar(self, **params: Unpack[Formula1RaceCalendarDefaultParams]) -> Formula1RaceCalendarResponse: ...
    @overload
    async def race_hub(self, **params: Unpack[Formula1RaceHubStreamParams]) -> BinaryIO: ...
    @overload
    async def race_hub(self, **params: Unpack[Formula1RaceHubTextResponseParams]) -> str: ...
    @overload
    async def race_hub(self, **params: Unpack[Formula1RaceHubDefaultParams]) -> Formula1RaceHubResponse: ...
    @overload
    async def season_awards(self, **params: Unpack[Formula1SeasonAwardsStreamParams]) -> BinaryIO: ...
    @overload
    async def season_awards(self, **params: Unpack[Formula1SeasonAwardsTextResponseParams]) -> str: ...
    @overload
    async def season_awards(self, **params: Unpack[Formula1SeasonAwardsDefaultParams]) -> Formula1SeasonAwardsResponse: ...
    @overload
    async def season_results(self, **params: Unpack[Formula1SeasonResultsStreamParams]) -> BinaryIO: ...
    @overload
    async def season_results(self, **params: Unpack[Formula1SeasonResultsTextResponseParams]) -> str: ...
    @overload
    async def season_results(self, **params: Unpack[Formula1SeasonResultsDefaultParams]) -> Formula1SeasonResultsResponse: ...
    @overload
    async def seasons(self, **params: Unpack[Formula1SeasonsStreamParams]) -> BinaryIO: ...
    @overload
    async def seasons(self, **params: Unpack[Formula1SeasonsTextResponseParams]) -> str: ...
    @overload
    async def seasons(self, **params: Unpack[Formula1SeasonsDefaultParams]) -> Formula1SeasonsResponse: ...
    @overload
    async def session_results(self, **params: Unpack[Formula1SessionResultsStreamParams]) -> BinaryIO: ...
    @overload
    async def session_results(self, **params: Unpack[Formula1SessionResultsTextResponseParams]) -> str: ...
    @overload
    async def session_results(self, **params: Unpack[Formula1SessionResultsDefaultParams]) -> Formula1SessionResultsResponse: ...
    @overload
    async def team(self, **params: Unpack[Formula1TeamStreamParams]) -> BinaryIO: ...
    @overload
    async def team(self, **params: Unpack[Formula1TeamTextResponseParams]) -> str: ...
    @overload
    async def team(self, **params: Unpack[Formula1TeamDefaultParams]) -> Formula1TeamResponse: ...
    @overload
    async def team_grid(self, **params: Unpack[Formula1TeamGridStreamParams]) -> BinaryIO: ...
    @overload
    async def team_grid(self, **params: Unpack[Formula1TeamGridTextResponseParams]) -> str: ...
    @overload
    async def team_grid(self, **params: Unpack[Formula1TeamGridDefaultParams]) -> Formula1TeamGridResponse: ...
    @overload
    async def team_season_results(self, **params: Unpack[Formula1TeamSeasonResultsStreamParams]) -> BinaryIO: ...
    @overload
    async def team_season_results(self, **params: Unpack[Formula1TeamSeasonResultsTextResponseParams]) -> str: ...
    @overload
    async def team_season_results(self, **params: Unpack[Formula1TeamSeasonResultsDefaultParams]) -> Formula1TeamSeasonResultsResponse: ...
    @overload
    async def team_standings(self, **params: Unpack[Formula1TeamStandingsStreamParams]) -> BinaryIO: ...
    @overload
    async def team_standings(self, **params: Unpack[Formula1TeamStandingsTextResponseParams]) -> str: ...
    @overload
    async def team_standings(self, **params: Unpack[Formula1TeamStandingsDefaultParams]) -> Formula1TeamStandingsResponse: ...

Formula1DriverDefaultParams = TypedDict('Formula1DriverDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'driver_slug': Required[str],
}, total=False)

Formula1DriverTextResponseParams = TypedDict('Formula1DriverTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'driver_slug': Required[str],
}, total=False)

Formula1DriverStreamParams = TypedDict('Formula1DriverStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'driver_slug': Required[str],
}, total=False)

Formula1DriverGridDefaultParams = TypedDict('Formula1DriverGridDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

Formula1DriverGridTextResponseParams = TypedDict('Formula1DriverGridTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

Formula1DriverGridStreamParams = TypedDict('Formula1DriverGridStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)

Formula1DriverSeasonResultsDefaultParams = TypedDict('Formula1DriverSeasonResultsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'driver_code': Required[str],
    'season': NotRequired[int],
    'driver_slug': NotRequired[str],
}, total=False)

Formula1DriverSeasonResultsTextResponseParams = TypedDict('Formula1DriverSeasonResultsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'driver_code': Required[str],
    'season': NotRequired[int],
    'driver_slug': NotRequired[str],
}, total=False)

Formula1DriverSeasonResultsStreamParams = TypedDict('Formula1DriverSeasonResultsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'driver_code': Required[str],
    'season': NotRequired[int],
    'driver_slug': NotRequired[str],
}, total=False)

Formula1DriverStandingsDefaultParams = TypedDict('Formula1DriverStandingsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'season': NotRequired[int],
}, total=False)

Formula1DriverStandingsTextResponseParams = TypedDict('Formula1DriverStandingsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'season': NotRequired[int],
}, total=False)

Formula1DriverStandingsStreamParams = TypedDict('Formula1DriverStandingsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'season': NotRequired[int],
}, total=False)

Formula1FantasyCircuitsDefaultParams = TypedDict('Formula1FantasyCircuitsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

Formula1FantasyCircuitsTextResponseParams = TypedDict('Formula1FantasyCircuitsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

Formula1FantasyCircuitsStreamParams = TypedDict('Formula1FantasyCircuitsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)

Formula1FantasyPlayerStatsDefaultParams = TypedDict('Formula1FantasyPlayerStatsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'player_id': Required[int],
}, total=False)

Formula1FantasyPlayerStatsTextResponseParams = TypedDict('Formula1FantasyPlayerStatsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'player_id': Required[int],
}, total=False)

Formula1FantasyPlayerStatsStreamParams = TypedDict('Formula1FantasyPlayerStatsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'player_id': Required[int],
}, total=False)

Formula1FantasyPlayersDefaultParams = TypedDict('Formula1FantasyPlayersDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'gameday_id': Required[int],
}, total=False)

Formula1FantasyPlayersTextResponseParams = TypedDict('Formula1FantasyPlayersTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'gameday_id': Required[int],
}, total=False)

Formula1FantasyPlayersStreamParams = TypedDict('Formula1FantasyPlayersStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'gameday_id': Required[int],
}, total=False)

Formula1FantasyReferenceDefaultParams = TypedDict('Formula1FantasyReferenceDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'resource': Required[Literal['boosters', 'constraints', 'countries', 'live-state', 'web-config', 'web-config-bundle', 'cloudinary', 'menu-items', 'partners', 'eos-config', 'mini-leagues']],
}, total=False)

Formula1FantasyReferenceTextResponseParams = TypedDict('Formula1FantasyReferenceTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'resource': Required[Literal['boosters', 'constraints', 'countries', 'live-state', 'web-config', 'web-config-bundle', 'cloudinary', 'menu-items', 'partners', 'eos-config', 'mini-leagues']],
}, total=False)

Formula1FantasyReferenceStreamParams = TypedDict('Formula1FantasyReferenceStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'resource': Required[Literal['boosters', 'constraints', 'countries', 'live-state', 'web-config', 'web-config-bundle', 'cloudinary', 'menu-items', 'partners', 'eos-config', 'mini-leagues']],
}, total=False)

Formula1FantasyScheduleDefaultParams = TypedDict('Formula1FantasyScheduleDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'view': NotRequired[Literal['sessions', 'combined']],
}, total=False)

Formula1FantasyScheduleTextResponseParams = TypedDict('Formula1FantasyScheduleTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'view': NotRequired[Literal['sessions', 'combined']],
}, total=False)

Formula1FantasyScheduleStreamParams = TypedDict('Formula1FantasyScheduleStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'view': NotRequired[Literal['sessions', 'combined']],
}, total=False)

Formula1FantasyTranslationsDefaultParams = TypedDict('Formula1FantasyTranslationsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'language': NotRequired[Literal['en', 'de', 'es', 'fr', 'it', 'nl', 'pt-br']],
}, total=False)

Formula1FantasyTranslationsTextResponseParams = TypedDict('Formula1FantasyTranslationsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'language': NotRequired[Literal['en', 'de', 'es', 'fr', 'it', 'nl', 'pt-br']],
}, total=False)

Formula1FantasyTranslationsStreamParams = TypedDict('Formula1FantasyTranslationsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'language': NotRequired[Literal['en', 'de', 'es', 'fr', 'it', 'nl', 'pt-br']],
}, total=False)

Formula1FiltersDefaultParams = TypedDict('Formula1FiltersDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

Formula1FiltersTextResponseParams = TypedDict('Formula1FiltersTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

Formula1FiltersStreamParams = TypedDict('Formula1FiltersStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)

Formula1JsonAwardsDefaultParams = TypedDict('Formula1JsonAwardsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'season': Required[int],
}, total=False)

Formula1JsonAwardsTextResponseParams = TypedDict('Formula1JsonAwardsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'season': Required[int],
}, total=False)

Formula1JsonAwardsStreamParams = TypedDict('Formula1JsonAwardsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'season': Required[int],
}, total=False)

Formula1JsonConstructorsDefaultParams = TypedDict('Formula1JsonConstructorsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'season': Required[int],
}, total=False)

Formula1JsonConstructorsTextResponseParams = TypedDict('Formula1JsonConstructorsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'season': Required[int],
}, total=False)

Formula1JsonConstructorsStreamParams = TypedDict('Formula1JsonConstructorsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'season': Required[int],
}, total=False)

Formula1JsonDriverAssemblyDefaultParams = TypedDict('Formula1JsonDriverAssemblyDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'reference': NotRequired[str],
    'identifier': NotRequired[str],
}, total=False)

Formula1JsonDriverAssemblyTextResponseParams = TypedDict('Formula1JsonDriverAssemblyTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'reference': NotRequired[str],
    'identifier': NotRequired[str],
}, total=False)

Formula1JsonDriverAssemblyStreamParams = TypedDict('Formula1JsonDriverAssemblyStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'reference': NotRequired[str],
    'identifier': NotRequired[str],
}, total=False)

Formula1JsonDriversDefaultParams = TypedDict('Formula1JsonDriversDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'season': Required[int],
}, total=False)

Formula1JsonDriversTextResponseParams = TypedDict('Formula1JsonDriversTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'season': Required[int],
}, total=False)

Formula1JsonDriversStreamParams = TypedDict('Formula1JsonDriversStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'season': Required[int],
}, total=False)

Formula1JsonEditorialDefaultParams = TypedDict('Formula1JsonEditorialDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'resource': Required[Literal['events', 'driver-listing', 'constructor-listing', 'race-calendar', 'results-archive']],
    'season': NotRequired[int],
}, total=False)

Formula1JsonEditorialTextResponseParams = TypedDict('Formula1JsonEditorialTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'resource': Required[Literal['events', 'driver-listing', 'constructor-listing', 'race-calendar', 'results-archive']],
    'season': NotRequired[int],
}, total=False)

Formula1JsonEditorialStreamParams = TypedDict('Formula1JsonEditorialStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'resource': Required[Literal['events', 'driver-listing', 'constructor-listing', 'race-calendar', 'results-archive']],
    'season': NotRequired[int],
}, total=False)

Formula1JsonEventTrackerDefaultParams = TypedDict('Formula1JsonEventTrackerDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

Formula1JsonEventTrackerTextResponseParams = TypedDict('Formula1JsonEventTrackerTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

Formula1JsonEventTrackerStreamParams = TypedDict('Formula1JsonEventTrackerStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)

Formula1JsonMeetingDatasetsDefaultParams = TypedDict('Formula1JsonMeetingDatasetsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'season': Required[int],
    'meeting': Required[int],
}, total=False)

Formula1JsonMeetingDatasetsTextResponseParams = TypedDict('Formula1JsonMeetingDatasetsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'season': Required[int],
    'meeting': Required[int],
}, total=False)

Formula1JsonMeetingDatasetsStreamParams = TypedDict('Formula1JsonMeetingDatasetsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'season': Required[int],
    'meeting': Required[int],
}, total=False)

Formula1JsonMeetingsDefaultParams = TypedDict('Formula1JsonMeetingsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'season': Required[int],
}, total=False)

Formula1JsonMeetingsTextResponseParams = TypedDict('Formula1JsonMeetingsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'season': Required[int],
}, total=False)

Formula1JsonMeetingsStreamParams = TypedDict('Formula1JsonMeetingsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'season': Required[int],
}, total=False)

Formula1JsonRaceAssemblyDefaultParams = TypedDict('Formula1JsonRaceAssemblyDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'meeting': NotRequired[int],
    'season': NotRequired[int],
    'identifier': NotRequired[str],
}, total=False)

Formula1JsonRaceAssemblyTextResponseParams = TypedDict('Formula1JsonRaceAssemblyTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'meeting': NotRequired[int],
    'season': NotRequired[int],
    'identifier': NotRequired[str],
}, total=False)

Formula1JsonRaceAssemblyStreamParams = TypedDict('Formula1JsonRaceAssemblyStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'meeting': NotRequired[int],
    'season': NotRequired[int],
    'identifier': NotRequired[str],
}, total=False)

Formula1JsonResultsDefaultParams = TypedDict('Formula1JsonResultsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'meeting': Required[int],
    'dataset': Required[Literal['race', 'qualifying', 'starting-grid', 'pitstops', 'fastestlaps', 'sprint', 'sprint-grid', 'sprint-shootout', 'practice']],
    'session': NotRequired[int],
}, total=False)

Formula1JsonResultsTextResponseParams = TypedDict('Formula1JsonResultsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'meeting': Required[int],
    'dataset': Required[Literal['race', 'qualifying', 'starting-grid', 'pitstops', 'fastestlaps', 'sprint', 'sprint-grid', 'sprint-shootout', 'practice']],
    'session': NotRequired[int],
}, total=False)

Formula1JsonResultsStreamParams = TypedDict('Formula1JsonResultsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'meeting': Required[int],
    'dataset': Required[Literal['race', 'qualifying', 'starting-grid', 'pitstops', 'fastestlaps', 'sprint', 'sprint-grid', 'sprint-shootout', 'practice']],
    'session': NotRequired[int],
}, total=False)

Formula1JsonSeasonAwardDefaultParams = TypedDict('Formula1JsonSeasonAwardDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'season': Required[int],
    'award': Required[Literal['fastest-laps', 'pole-positions', 'fastest-pit-stops', 'driver-of-the-day']],
}, total=False)

Formula1JsonSeasonAwardTextResponseParams = TypedDict('Formula1JsonSeasonAwardTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'season': Required[int],
    'award': Required[Literal['fastest-laps', 'pole-positions', 'fastest-pit-stops', 'driver-of-the-day']],
}, total=False)

Formula1JsonSeasonAwardStreamParams = TypedDict('Formula1JsonSeasonAwardStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'season': Required[int],
    'award': Required[Literal['fastest-laps', 'pole-positions', 'fastest-pit-stops', 'driver-of-the-day']],
}, total=False)

Formula1JsonTeamAssemblyDefaultParams = TypedDict('Formula1JsonTeamAssemblyDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'key': NotRequired[str],
    'identifier': NotRequired[str],
}, total=False)

Formula1JsonTeamAssemblyTextResponseParams = TypedDict('Formula1JsonTeamAssemblyTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'key': NotRequired[str],
    'identifier': NotRequired[str],
}, total=False)

Formula1JsonTeamAssemblyStreamParams = TypedDict('Formula1JsonTeamAssemblyStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'key': NotRequired[str],
    'identifier': NotRequired[str],
}, total=False)

Formula1MeetingsDefaultParams = TypedDict('Formula1MeetingsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'season': NotRequired[int],
}, total=False)

Formula1MeetingsTextResponseParams = TypedDict('Formula1MeetingsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'season': NotRequired[int],
}, total=False)

Formula1MeetingsStreamParams = TypedDict('Formula1MeetingsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'season': NotRequired[int],
}, total=False)

Formula1RaceCalendarDefaultParams = TypedDict('Formula1RaceCalendarDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'season': NotRequired[int],
}, total=False)

Formula1RaceCalendarTextResponseParams = TypedDict('Formula1RaceCalendarTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'season': NotRequired[int],
}, total=False)

Formula1RaceCalendarStreamParams = TypedDict('Formula1RaceCalendarStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'season': NotRequired[int],
}, total=False)

Formula1RaceHubDefaultParams = TypedDict('Formula1RaceHubDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'event_slug': Required[str],
    'season': NotRequired[int],
}, total=False)

Formula1RaceHubTextResponseParams = TypedDict('Formula1RaceHubTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'event_slug': Required[str],
    'season': NotRequired[int],
}, total=False)

Formula1RaceHubStreamParams = TypedDict('Formula1RaceHubStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'event_slug': Required[str],
    'season': NotRequired[int],
}, total=False)

Formula1SeasonAwardsDefaultParams = TypedDict('Formula1SeasonAwardsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'season': NotRequired[int],
    'award': Required[Literal['fastest-laps', 'pole-positions', 'fastest-pit-stops', 'driver-of-the-day']],
}, total=False)

Formula1SeasonAwardsTextResponseParams = TypedDict('Formula1SeasonAwardsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'season': NotRequired[int],
    'award': Required[Literal['fastest-laps', 'pole-positions', 'fastest-pit-stops', 'driver-of-the-day']],
}, total=False)

Formula1SeasonAwardsStreamParams = TypedDict('Formula1SeasonAwardsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'season': NotRequired[int],
    'award': Required[Literal['fastest-laps', 'pole-positions', 'fastest-pit-stops', 'driver-of-the-day']],
}, total=False)

Formula1SeasonResultsDefaultParams = TypedDict('Formula1SeasonResultsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'season': NotRequired[int],
}, total=False)

Formula1SeasonResultsTextResponseParams = TypedDict('Formula1SeasonResultsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'season': NotRequired[int],
}, total=False)

Formula1SeasonResultsStreamParams = TypedDict('Formula1SeasonResultsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'season': NotRequired[int],
}, total=False)

Formula1SeasonsDefaultParams = TypedDict('Formula1SeasonsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

Formula1SeasonsTextResponseParams = TypedDict('Formula1SeasonsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

Formula1SeasonsStreamParams = TypedDict('Formula1SeasonsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)

Formula1SessionResultsDefaultParams = TypedDict('Formula1SessionResultsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'meeting_id': Required[int],
    'session': Required[Literal['race-result', 'qualifying', 'starting-grid', 'practice-1', 'practice-2', 'practice-3', 'pit-stop-summary', 'fastest-laps', 'sprint-results', 'sprint-grid', 'sprint-qualifying']],
    'season': NotRequired[int],
    'meeting_slug': NotRequired[str],
}, total=False)

Formula1SessionResultsTextResponseParams = TypedDict('Formula1SessionResultsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'meeting_id': Required[int],
    'session': Required[Literal['race-result', 'qualifying', 'starting-grid', 'practice-1', 'practice-2', 'practice-3', 'pit-stop-summary', 'fastest-laps', 'sprint-results', 'sprint-grid', 'sprint-qualifying']],
    'season': NotRequired[int],
    'meeting_slug': NotRequired[str],
}, total=False)

Formula1SessionResultsStreamParams = TypedDict('Formula1SessionResultsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'meeting_id': Required[int],
    'session': Required[Literal['race-result', 'qualifying', 'starting-grid', 'practice-1', 'practice-2', 'practice-3', 'pit-stop-summary', 'fastest-laps', 'sprint-results', 'sprint-grid', 'sprint-qualifying']],
    'season': NotRequired[int],
    'meeting_slug': NotRequired[str],
}, total=False)

Formula1TeamDefaultParams = TypedDict('Formula1TeamDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'team_slug': Required[str],
}, total=False)

Formula1TeamTextResponseParams = TypedDict('Formula1TeamTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'team_slug': Required[str],
}, total=False)

Formula1TeamStreamParams = TypedDict('Formula1TeamStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'team_slug': Required[str],
}, total=False)

Formula1TeamGridDefaultParams = TypedDict('Formula1TeamGridDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

Formula1TeamGridTextResponseParams = TypedDict('Formula1TeamGridTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

Formula1TeamGridStreamParams = TypedDict('Formula1TeamGridStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)

Formula1TeamSeasonResultsDefaultParams = TypedDict('Formula1TeamSeasonResultsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'team': Required[str],
    'season': NotRequired[int],
}, total=False)

Formula1TeamSeasonResultsTextResponseParams = TypedDict('Formula1TeamSeasonResultsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'team': Required[str],
    'season': NotRequired[int],
}, total=False)

Formula1TeamSeasonResultsStreamParams = TypedDict('Formula1TeamSeasonResultsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'team': Required[str],
    'season': NotRequired[int],
}, total=False)

Formula1TeamStandingsDefaultParams = TypedDict('Formula1TeamStandingsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'season': NotRequired[int],
}, total=False)

Formula1TeamStandingsTextResponseParams = TypedDict('Formula1TeamStandingsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'season': NotRequired[int],
}, total=False)

Formula1TeamStandingsStreamParams = TypedDict('Formula1TeamStandingsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'season': NotRequired[int],
}, total=False)
