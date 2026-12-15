"""Platform-specific convenience clients."""
from __future__ import annotations
from typing import Any
from .client import CrawloraClient
from .async_client import AsyncCrawloraClient

class Formula1Client(CrawloraClient):
    """Synchronous Formula 1 API client."""
    def __init__(self, *args: Any, **kwargs: Any) -> None:
        kwargs.setdefault('user_agent', 'crawlora-formula1-python/0.1.0')
        super().__init__(*args, **kwargs)

    def driver(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('formula1-driver', params, response_type=response_type, timeout=timeout, headers=headers)

    def driver_grid(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('formula1-driver-grid', params, response_type=response_type, timeout=timeout, headers=headers)

    def driver_season_results(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('formula1-driver-season-results', params, response_type=response_type, timeout=timeout, headers=headers)

    def driver_standings(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('formula1-driver-standings', params, response_type=response_type, timeout=timeout, headers=headers)

    def fantasy_circuits(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('formula1-fantasy-circuits', params, response_type=response_type, timeout=timeout, headers=headers)

    def fantasy_player_stats(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('formula1-fantasy-player-stats', params, response_type=response_type, timeout=timeout, headers=headers)

    def fantasy_players(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('formula1-fantasy-players', params, response_type=response_type, timeout=timeout, headers=headers)

    def fantasy_reference(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('formula1-fantasy-reference', params, response_type=response_type, timeout=timeout, headers=headers)

    def fantasy_schedule(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('formula1-fantasy-schedule', params, response_type=response_type, timeout=timeout, headers=headers)

    def fantasy_translations(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('formula1-fantasy-translations', params, response_type=response_type, timeout=timeout, headers=headers)

    def filters(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('formula1-filters', params, response_type=response_type, timeout=timeout, headers=headers)

    def json_awards(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('formula1-json-awards', params, response_type=response_type, timeout=timeout, headers=headers)

    def json_constructors(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('formula1-json-constructors', params, response_type=response_type, timeout=timeout, headers=headers)

    def json_driver_assembly(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('formula1-json-driver-assembly', params, response_type=response_type, timeout=timeout, headers=headers)

    def json_drivers(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('formula1-json-drivers', params, response_type=response_type, timeout=timeout, headers=headers)

    def json_editorial(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('formula1-json-editorial', params, response_type=response_type, timeout=timeout, headers=headers)

    def json_event_tracker(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('formula1-json-event-tracker', params, response_type=response_type, timeout=timeout, headers=headers)

    def json_meeting_datasets(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('formula1-json-meeting-datasets', params, response_type=response_type, timeout=timeout, headers=headers)

    def json_meetings(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('formula1-json-meetings', params, response_type=response_type, timeout=timeout, headers=headers)

    def json_race_assembly(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('formula1-json-race-assembly', params, response_type=response_type, timeout=timeout, headers=headers)

    def json_results(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('formula1-json-results', params, response_type=response_type, timeout=timeout, headers=headers)

    def json_season_award(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('formula1-json-season-award', params, response_type=response_type, timeout=timeout, headers=headers)

    def json_team_assembly(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('formula1-json-team-assembly', params, response_type=response_type, timeout=timeout, headers=headers)

    def meetings(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('formula1-meetings', params, response_type=response_type, timeout=timeout, headers=headers)

    def race_calendar(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('formula1-race-calendar', params, response_type=response_type, timeout=timeout, headers=headers)

    def race_hub(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('formula1-race-hub', params, response_type=response_type, timeout=timeout, headers=headers)

    def season_awards(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('formula1-season-awards', params, response_type=response_type, timeout=timeout, headers=headers)

    def season_results(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('formula1-season-results', params, response_type=response_type, timeout=timeout, headers=headers)

    def seasons(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('formula1-seasons', params, response_type=response_type, timeout=timeout, headers=headers)

    def session_results(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('formula1-session-results', params, response_type=response_type, timeout=timeout, headers=headers)

    def team(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('formula1-team', params, response_type=response_type, timeout=timeout, headers=headers)

    def team_grid(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('formula1-team-grid', params, response_type=response_type, timeout=timeout, headers=headers)

    def team_season_results(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('formula1-team-season-results', params, response_type=response_type, timeout=timeout, headers=headers)

    def team_standings(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('formula1-team-standings', params, response_type=response_type, timeout=timeout, headers=headers)

class AsyncFormula1Client(AsyncCrawloraClient):
    """Asynchronous Formula 1 API client."""
    def __init__(self, *args: Any, **kwargs: Any) -> None:
        kwargs.setdefault('user_agent', 'crawlora-formula1-python/0.1.0')
        super().__init__(*args, **kwargs)

    async def driver(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('formula1-driver', params, response_type=response_type, timeout=timeout, headers=headers)

    async def driver_grid(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('formula1-driver-grid', params, response_type=response_type, timeout=timeout, headers=headers)

    async def driver_season_results(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('formula1-driver-season-results', params, response_type=response_type, timeout=timeout, headers=headers)

    async def driver_standings(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('formula1-driver-standings', params, response_type=response_type, timeout=timeout, headers=headers)

    async def fantasy_circuits(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('formula1-fantasy-circuits', params, response_type=response_type, timeout=timeout, headers=headers)

    async def fantasy_player_stats(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('formula1-fantasy-player-stats', params, response_type=response_type, timeout=timeout, headers=headers)

    async def fantasy_players(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('formula1-fantasy-players', params, response_type=response_type, timeout=timeout, headers=headers)

    async def fantasy_reference(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('formula1-fantasy-reference', params, response_type=response_type, timeout=timeout, headers=headers)

    async def fantasy_schedule(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('formula1-fantasy-schedule', params, response_type=response_type, timeout=timeout, headers=headers)

    async def fantasy_translations(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('formula1-fantasy-translations', params, response_type=response_type, timeout=timeout, headers=headers)

    async def filters(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('formula1-filters', params, response_type=response_type, timeout=timeout, headers=headers)

    async def json_awards(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('formula1-json-awards', params, response_type=response_type, timeout=timeout, headers=headers)

    async def json_constructors(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('formula1-json-constructors', params, response_type=response_type, timeout=timeout, headers=headers)

    async def json_driver_assembly(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('formula1-json-driver-assembly', params, response_type=response_type, timeout=timeout, headers=headers)

    async def json_drivers(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('formula1-json-drivers', params, response_type=response_type, timeout=timeout, headers=headers)

    async def json_editorial(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('formula1-json-editorial', params, response_type=response_type, timeout=timeout, headers=headers)

    async def json_event_tracker(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('formula1-json-event-tracker', params, response_type=response_type, timeout=timeout, headers=headers)

    async def json_meeting_datasets(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('formula1-json-meeting-datasets', params, response_type=response_type, timeout=timeout, headers=headers)

    async def json_meetings(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('formula1-json-meetings', params, response_type=response_type, timeout=timeout, headers=headers)

    async def json_race_assembly(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('formula1-json-race-assembly', params, response_type=response_type, timeout=timeout, headers=headers)

    async def json_results(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('formula1-json-results', params, response_type=response_type, timeout=timeout, headers=headers)

    async def json_season_award(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('formula1-json-season-award', params, response_type=response_type, timeout=timeout, headers=headers)

    async def json_team_assembly(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('formula1-json-team-assembly', params, response_type=response_type, timeout=timeout, headers=headers)

    async def meetings(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('formula1-meetings', params, response_type=response_type, timeout=timeout, headers=headers)

    async def race_calendar(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('formula1-race-calendar', params, response_type=response_type, timeout=timeout, headers=headers)

    async def race_hub(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('formula1-race-hub', params, response_type=response_type, timeout=timeout, headers=headers)

    async def season_awards(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('formula1-season-awards', params, response_type=response_type, timeout=timeout, headers=headers)

    async def season_results(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('formula1-season-results', params, response_type=response_type, timeout=timeout, headers=headers)

    async def seasons(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('formula1-seasons', params, response_type=response_type, timeout=timeout, headers=headers)

    async def session_results(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('formula1-session-results', params, response_type=response_type, timeout=timeout, headers=headers)

    async def team(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('formula1-team', params, response_type=response_type, timeout=timeout, headers=headers)

    async def team_grid(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('formula1-team-grid', params, response_type=response_type, timeout=timeout, headers=headers)

    async def team_season_results(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('formula1-team-season-results', params, response_type=response_type, timeout=timeout, headers=headers)

    async def team_standings(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('formula1-team-standings', params, response_type=response_type, timeout=timeout, headers=headers)
