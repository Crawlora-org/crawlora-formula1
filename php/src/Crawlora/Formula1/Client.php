<?php

declare(strict_types=1);

namespace Crawlora\Formula1;

class CrawloraException extends \RuntimeException
{
    public function __construct(string $message, public readonly ?int $status = null, public readonly ?string $operationId = null, public readonly ?string $responseBody = null, ?\Throwable $previous = null)
    {
        parent::__construct($message, 0, $previous);
    }
}

class ClientException extends CrawloraException {}
class ServerException extends CrawloraException {}
class NetworkException extends CrawloraException {}

final class Client
{
    private static array $operations;
    private bool $closed = false;
    private string $apiKey;
    private string $baseUrl;
    private float $timeout;
    private ?\Closure $transport;

    public const PLATFORM = 'formula1';
    public const VERSION = '0.1.0';
    public const OPERATION_COUNT = 34;
    public const OPERATION_IDS = ["formula1-driver", "formula1-driver-grid", "formula1-driver-season-results", "formula1-driver-standings", "formula1-fantasy-circuits", "formula1-fantasy-player-stats", "formula1-fantasy-players", "formula1-fantasy-reference", "formula1-fantasy-schedule", "formula1-fantasy-translations", "formula1-filters", "formula1-json-awards", "formula1-json-constructors", "formula1-json-driver-assembly", "formula1-json-drivers", "formula1-json-editorial", "formula1-json-event-tracker", "formula1-json-meeting-datasets", "formula1-json-meetings", "formula1-json-race-assembly", "formula1-json-results", "formula1-json-season-award", "formula1-json-team-assembly", "formula1-meetings", "formula1-race-calendar", "formula1-race-hub", "formula1-season-awards", "formula1-season-results", "formula1-seasons", "formula1-session-results", "formula1-team", "formula1-team-grid", "formula1-team-season-results", "formula1-team-standings"];

    public function __construct(?string $apiKey = null, string $baseUrl = 'https://api.crawlora.net/api/v1', float $timeout = 30.0, ?callable $transport = null)
    {
        $this->apiKey = $apiKey ?? (getenv('CRAWLORA_API_KEY') ?: '');
        $this->baseUrl = rtrim($baseUrl, '/');
        $this->timeout = $timeout;
        $this->transport = $transport === null ? null : \Closure::fromCallable($transport);
        self::$operations ??= json_decode(<<<'JSON'
{"formula1-driver": {"bodyParam": null, "bodyRequired": false, "id": "formula1-driver", "method": "GET", "params": [{"description": "Driver profile slug from a season page or standings row, such as kimi-antonelli example(kimi-antonelli)", "in": "query", "name": "driver_slug", "required": true, "type": "string", "x-example": "kimi-antonelli"}], "path": "/formula1/driver", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "driver_slug", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "formula1-driver-grid": {"bodyParam": null, "bodyRequired": false, "id": "formula1-driver-grid", "method": "GET", "params": [], "path": "/formula1/driver-grid", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "formula1-driver-season-results": {"bodyParam": null, "bodyRequired": false, "id": "formula1-driver-season-results", "method": "GET", "params": [{"description": "Uppercase driver code from formula1-driver-standings, such as ANDANT01 example(ANDANT01)", "in": "query", "name": "driver_code", "required": true, "type": "string", "x-example": "ANDANT01"}, {"description": "Four-digit championship year, 1950 through the current season; defaults to the current season example(2026)", "in": "query", "name": "season", "type": "integer", "x-example": 2026}, {"description": "Driver profile slug used only in the upstream URL; a placeholder is used when omitted example(kimi-antonelli)", "in": "query", "name": "driver_slug", "type": "string", "x-example": "kimi-antonelli"}], "path": "/formula1/driver-season-results", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "driver_code", "required": true, "type": "string"}, {"in": "query", "name": "season", "type": "integer"}, {"in": "query", "name": "driver_slug", "type": "string"}], "security": ["ApiKeyAuth"]}, "formula1-driver-standings": {"bodyParam": null, "bodyRequired": false, "id": "formula1-driver-standings", "method": "GET", "params": [{"description": "Four-digit championship year, 1950 through the current season; defaults to the current season example(2026)", "in": "query", "name": "season", "type": "integer", "x-example": 2026}], "path": "/formula1/driver-standings", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "season", "type": "integer"}], "security": ["ApiKeyAuth"]}, "formula1-fantasy-circuits": {"bodyParam": null, "bodyRequired": false, "id": "formula1-fantasy-circuits", "method": "GET", "params": [], "path": "/formula1/fantasy/circuits", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "formula1-fantasy-player-stats": {"bodyParam": null, "bodyRequired": false, "id": "formula1-fantasy-player-stats", "method": "GET", "params": [{"description": "F1 Fantasy PlayerId of a driver or constructor, taken from formula1-fantasy-players", "in": "query", "maximum": 999999, "minimum": 1, "name": "player_id", "required": true, "type": "integer", "x-example": 18}], "path": "/formula1/fantasy/player-stats", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "player_id", "required": true, "type": "integer"}], "security": ["ApiKeyAuth"]}, "formula1-fantasy-players": {"bodyParam": null, "bodyRequired": false, "id": "formula1-fantasy-players", "method": "GET", "params": [{"description": "F1 Fantasy gameday id: one per race weekend, from 1 to the last published round (23 in 2026); discover ids with formula1-fantasy-schedule", "in": "query", "maximum": 99, "minimum": 1, "name": "gameday_id", "required": true, "type": "integer", "x-example": 1}], "path": "/formula1/fantasy/players", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "gameday_id", "required": true, "type": "integer"}], "security": ["ApiKeyAuth"]}, "formula1-fantasy-reference": {"bodyParam": null, "bodyRequired": false, "id": "formula1-fantasy-reference", "method": "GET", "params": [{"description": "Reference feed: boosters, constraints, countries, live-state, web-config, web-config-bundle, cloudinary, menu-items, partners, eos-config or mini-leagues", "enum": ["boosters", "constraints", "countries", "live-state", "web-config", "web-config-bundle", "cloudinary", "menu-items", "partners", "eos-config", "mini-leagues"], "in": "query", "name": "resource", "required": true, "type": "string", "x-example": "constraints"}], "path": "/formula1/fantasy/reference", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["boosters", "constraints", "countries", "live-state", "web-config", "web-config-bundle", "cloudinary", "menu-items", "partners", "eos-config", "mini-leagues"], "in": "query", "name": "resource", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "formula1-fantasy-schedule": {"bodyParam": null, "bodyRequired": false, "id": "formula1-fantasy-schedule", "method": "GET", "params": [{"description": "Schedule shape: sessions (flat fixture list, default) or combined (fixtures plus circuit configurations)", "enum": ["sessions", "combined"], "in": "query", "name": "view", "type": "string", "x-example": "sessions"}], "path": "/formula1/fantasy/schedule", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["sessions", "combined"], "in": "query", "name": "view", "type": "string"}], "security": ["ApiKeyAuth"]}, "formula1-fantasy-translations": {"bodyParam": null, "bodyRequired": false, "id": "formula1-fantasy-translations", "method": "GET", "params": [{"description": "Translation language: en (default), de, es, fr, it, nl or pt-br", "enum": ["en", "de", "es", "fr", "it", "nl", "pt-br"], "in": "query", "name": "language", "type": "string", "x-example": "en"}], "path": "/formula1/fantasy/translations", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["en", "de", "es", "fr", "it", "nl", "pt-br"], "in": "query", "name": "language", "type": "string"}], "security": ["ApiKeyAuth"]}, "formula1-filters": {"bodyParam": null, "bodyRequired": false, "id": "formula1-filters", "method": "GET", "params": [], "path": "/formula1/filters", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "formula1-json-awards": {"bodyParam": null, "bodyRequired": false, "id": "formula1-json-awards", "method": "GET", "params": [{"description": "Four-digit championship year, 1950 through next season example(2026)", "in": "query", "name": "season", "required": true, "type": "integer", "x-example": 2026}], "path": "/formula1/json/awards", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "season", "required": true, "type": "integer"}], "security": ["ApiKeyAuth"]}, "formula1-json-constructors": {"bodyParam": null, "bodyRequired": false, "id": "formula1-json-constructors", "method": "GET", "params": [{"description": "Four-digit championship year, 1950 through next season example(2026)", "in": "query", "name": "season", "required": true, "type": "integer", "x-example": 2026}], "path": "/formula1/json/constructors", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "season", "required": true, "type": "integer"}], "security": ["ApiKeyAuth"]}, "formula1-json-driver-assembly": {"bodyParam": null, "bodyRequired": false, "id": "formula1-json-driver-assembly", "method": "GET", "params": [{"description": "Alphanumeric driver reference from formula1-json-drivers, such as ALEALB01 example(ALEALB01)", "in": "query", "name": "reference", "type": "string", "x-example": "ALEALB01"}, {"description": "Driver identifier (lowercase letters and hyphens) such as alexander-albon example(alexander-albon)", "in": "query", "name": "identifier", "type": "string", "x-example": "alexander-albon"}], "path": "/formula1/json/driver-assembly", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "reference", "type": "string"}, {"in": "query", "name": "identifier", "type": "string"}], "security": ["ApiKeyAuth"]}, "formula1-json-drivers": {"bodyParam": null, "bodyRequired": false, "id": "formula1-json-drivers", "method": "GET", "params": [{"description": "Four-digit championship year, 1950 through next season example(2026)", "in": "query", "name": "season", "required": true, "type": "integer", "x-example": 2026}], "path": "/formula1/json/drivers", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "season", "required": true, "type": "integer"}], "security": ["ApiKeyAuth"]}, "formula1-json-editorial": {"bodyParam": null, "bodyRequired": false, "id": "formula1-json-editorial", "method": "GET", "params": [{"description": "Resource: events, driver-listing, constructor-listing, race-calendar or results-archive", "enum": ["events", "driver-listing", "constructor-listing", "race-calendar", "results-archive"], "in": "query", "name": "resource", "required": true, "type": "string", "x-example": "events"}, {"description": "Four-digit championship year; required for events, driver-listing, constructor-listing and results-archive, and not accepted for race-calendar example(2026)", "in": "query", "name": "season", "type": "integer", "x-example": 2026}], "path": "/formula1/json/editorial", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["events", "driver-listing", "constructor-listing", "race-calendar", "results-archive"], "in": "query", "name": "resource", "required": true, "type": "string"}, {"in": "query", "name": "season", "type": "integer"}], "security": ["ApiKeyAuth"]}, "formula1-json-event-tracker": {"bodyParam": null, "bodyRequired": false, "id": "formula1-json-event-tracker", "method": "GET", "params": [], "path": "/formula1/json/event-tracker", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "formula1-json-meeting-datasets": {"bodyParam": null, "bodyRequired": false, "id": "formula1-json-meeting-datasets", "method": "GET", "params": [{"description": "Four-digit championship year example(2026)", "in": "query", "name": "season", "required": true, "type": "integer", "x-example": 2026}, {"description": "Numeric meeting id from formula1-json-meetings example(1299)", "in": "query", "name": "meeting", "required": true, "type": "integer", "x-example": 1299}], "path": "/formula1/json/meeting-datasets", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "season", "required": true, "type": "integer"}, {"in": "query", "name": "meeting", "required": true, "type": "integer"}], "security": ["ApiKeyAuth"]}, "formula1-json-meetings": {"bodyParam": null, "bodyRequired": false, "id": "formula1-json-meetings", "method": "GET", "params": [{"description": "Four-digit championship year, 1950 through next season example(2026)", "in": "query", "name": "season", "required": true, "type": "integer", "x-example": 2026}], "path": "/formula1/json/meetings", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "season", "required": true, "type": "integer"}], "security": ["ApiKeyAuth"]}, "formula1-json-race-assembly": {"bodyParam": null, "bodyRequired": false, "id": "formula1-json-race-assembly", "method": "GET", "params": [{"description": "Numeric meeting id from formula1-json-meetings; use it alone example(1299)", "in": "query", "name": "meeting", "type": "integer", "x-example": 1299}, {"description": "Four-digit championship year for the season+identifier mode example(2026)", "in": "query", "name": "season", "type": "integer", "x-example": 2026}, {"description": "Race identifier (lowercase letters, numbers, hyphens) such as brazil; required with season example(brazil)", "in": "query", "name": "identifier", "type": "string", "x-example": "brazil"}], "path": "/formula1/json/race-assembly", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "meeting", "type": "integer"}, {"in": "query", "name": "season", "type": "integer"}, {"in": "query", "name": "identifier", "type": "string"}], "security": ["ApiKeyAuth"]}, "formula1-json-results": {"bodyParam": null, "bodyRequired": false, "id": "formula1-json-results", "method": "GET", "params": [{"description": "Numeric meeting id from formula1-json-meetings example(1299)", "in": "query", "name": "meeting", "required": true, "type": "integer", "x-example": 1299}, {"description": "Dataset: race, qualifying, starting-grid, pitstops, fastestlaps, sprint, sprint-grid, sprint-shootout or practice", "enum": ["race", "qualifying", "starting-grid", "pitstops", "fastestlaps", "sprint", "sprint-grid", "sprint-shootout", "practice"], "in": "query", "name": "dataset", "required": true, "type": "string", "x-example": "race"}, {"description": "Practice session, 1 to 3; required for the practice dataset and rejected for the others example(1)", "in": "query", "name": "session", "type": "integer", "x-example": 1}], "path": "/formula1/json/results", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "meeting", "required": true, "type": "integer"}, {"enum": ["race", "qualifying", "starting-grid", "pitstops", "fastestlaps", "sprint", "sprint-grid", "sprint-shootout", "practice"], "in": "query", "name": "dataset", "required": true, "type": "string"}, {"in": "query", "name": "session", "type": "integer"}], "security": ["ApiKeyAuth"]}, "formula1-json-season-award": {"bodyParam": null, "bodyRequired": false, "id": "formula1-json-season-award", "method": "GET", "params": [{"description": "Four-digit championship year example(2026)", "in": "query", "name": "season", "required": true, "type": "integer", "x-example": 2026}, {"description": "Award: fastest-laps, pole-positions, fastest-pit-stops or driver-of-the-day", "enum": ["fastest-laps", "pole-positions", "fastest-pit-stops", "driver-of-the-day"], "in": "query", "name": "award", "required": true, "type": "string", "x-example": "pole-positions"}], "path": "/formula1/json/season-award", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "season", "required": true, "type": "integer"}, {"enum": ["fastest-laps", "pole-positions", "fastest-pit-stops", "driver-of-the-day"], "in": "query", "name": "award", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "formula1-json-team-assembly": {"bodyParam": null, "bodyRequired": false, "id": "formula1-json-team-assembly", "method": "GET", "params": [{"description": "Numeric team key from the constructor listing, such as 543 example(543)", "in": "query", "name": "key", "type": "string", "x-example": "543"}, {"description": "Team identifier (lowercase letters, numbers and hyphens) such as mercedes example(mercedes)", "in": "query", "name": "identifier", "type": "string", "x-example": "mercedes"}], "path": "/formula1/json/team-assembly", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "key", "type": "string"}, {"in": "query", "name": "identifier", "type": "string"}], "security": ["ApiKeyAuth"]}, "formula1-meetings": {"bodyParam": null, "bodyRequired": false, "id": "formula1-meetings", "method": "GET", "params": [{"description": "Four-digit championship year, 1950 through the current season; defaults to the current season example(2026)", "in": "query", "name": "season", "type": "integer", "x-example": 2026}], "path": "/formula1/meetings", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "season", "type": "integer"}], "security": ["ApiKeyAuth"]}, "formula1-race-calendar": {"bodyParam": null, "bodyRequired": false, "id": "formula1-race-calendar", "method": "GET", "params": [{"description": "Four-digit championship year, 2018 through next season; defaults to the current season example(2026)", "in": "query", "name": "season", "type": "integer", "x-example": 2026}], "path": "/formula1/race-calendar", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "season", "type": "integer"}], "security": ["ApiKeyAuth"]}, "formula1-race-hub": {"bodyParam": null, "bodyRequired": false, "id": "formula1-race-hub", "method": "GET", "params": [{"description": "Race-hub event slug from formula1-race-calendar, such as brazil or united-arab-emirates example(brazil)", "in": "query", "name": "event_slug", "required": true, "type": "string", "x-example": "brazil"}, {"description": "Four-digit championship year, 2018 through next season; defaults to the current season example(2026)", "in": "query", "name": "season", "type": "integer", "x-example": 2026}], "path": "/formula1/race-hub", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "event_slug", "required": true, "type": "string"}, {"in": "query", "name": "season", "type": "integer"}], "security": ["ApiKeyAuth"]}, "formula1-season-awards": {"bodyParam": null, "bodyRequired": false, "id": "formula1-season-awards", "method": "GET", "params": [{"description": "Four-digit championship year, 1950 through the current season; defaults to the current season example(2026)", "in": "query", "name": "season", "type": "integer", "x-example": 2026}, {"description": "Season award: fastest-laps, pole-positions, fastest-pit-stops or driver-of-the-day", "enum": ["fastest-laps", "pole-positions", "fastest-pit-stops", "driver-of-the-day"], "in": "query", "name": "award", "required": true, "type": "string", "x-example": "pole-positions"}], "path": "/formula1/season-awards", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "season", "type": "integer"}, {"enum": ["fastest-laps", "pole-positions", "fastest-pit-stops", "driver-of-the-day"], "in": "query", "name": "award", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "formula1-season-results": {"bodyParam": null, "bodyRequired": false, "id": "formula1-season-results", "method": "GET", "params": [{"description": "Four-digit championship year, 1950 through the current season; defaults to the current season example(2026)", "in": "query", "name": "season", "type": "integer", "x-example": 2026}], "path": "/formula1/season-results", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "season", "type": "integer"}], "security": ["ApiKeyAuth"]}, "formula1-seasons": {"bodyParam": null, "bodyRequired": false, "id": "formula1-seasons", "method": "GET", "params": [], "path": "/formula1/seasons", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "formula1-session-results": {"bodyParam": null, "bodyRequired": false, "id": "formula1-session-results", "method": "GET", "params": [{"description": "Numeric meeting id from formula1-meetings, such as 1299 example(1299)", "in": "query", "name": "meeting_id", "required": true, "type": "integer", "x-example": 1299}, {"description": "Session view: race-result, qualifying, starting-grid, practice-1, practice-2, practice-3, pit-stop-summary, fastest-laps, sprint-results, sprint-grid or sprint-qualifying", "enum": ["race-result", "qualifying", "starting-grid", "practice-1", "practice-2", "practice-3", "pit-stop-summary", "fastest-laps", "sprint-results", "sprint-grid", "sprint-qualifying"], "in": "query", "name": "session", "required": true, "type": "string", "x-example": "race-result"}, {"description": "Four-digit season used in the upstream URL only; the meeting id selects the data. Defaults to the current season example(2026)", "in": "query", "name": "season", "type": "integer", "x-example": 2026}, {"description": "Results-archive slug used in the upstream URL only; the meeting id selects the data. Defaults to a fixed placeholder example(brazil)", "in": "query", "name": "meeting_slug", "type": "string", "x-example": "brazil"}], "path": "/formula1/session-results", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "meeting_id", "required": true, "type": "integer"}, {"enum": ["race-result", "qualifying", "starting-grid", "practice-1", "practice-2", "practice-3", "pit-stop-summary", "fastest-laps", "sprint-results", "sprint-grid", "sprint-qualifying"], "in": "query", "name": "session", "required": true, "type": "string"}, {"in": "query", "name": "season", "type": "integer"}, {"in": "query", "name": "meeting_slug", "type": "string"}], "security": ["ApiKeyAuth"]}, "formula1-team": {"bodyParam": null, "bodyRequired": false, "id": "formula1-team", "method": "GET", "params": [{"description": "Team profile slug from a season page or standings row, such as mercedes example(mercedes)", "in": "query", "name": "team_slug", "required": true, "type": "string", "x-example": "mercedes"}], "path": "/formula1/team", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "team_slug", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "formula1-team-grid": {"bodyParam": null, "bodyRequired": false, "id": "formula1-team-grid", "method": "GET", "params": [], "path": "/formula1/team-grid", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "formula1-team-season-results": {"bodyParam": null, "bodyRequired": false, "id": "formula1-team-season-results", "method": "GET", "params": [{"description": "Results-archive team value from formula1-team-standings, such as Mercedes or Williams-Renault; matched case-insensitively example(Mercedes)", "in": "query", "name": "team", "required": true, "type": "string", "x-example": "Mercedes"}, {"description": "Four-digit championship year, 1950 through the current season; defaults to the current season example(2026)", "in": "query", "name": "season", "type": "integer", "x-example": 2026}], "path": "/formula1/team-season-results", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "team", "required": true, "type": "string"}, {"in": "query", "name": "season", "type": "integer"}], "security": ["ApiKeyAuth"]}, "formula1-team-standings": {"bodyParam": null, "bodyRequired": false, "id": "formula1-team-standings", "method": "GET", "params": [{"description": "Four-digit championship year, 1950 through the current season; defaults to the current season example(2026)", "in": "query", "name": "season", "type": "integer", "x-example": 2026}], "path": "/formula1/team-standings", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "season", "type": "integer"}], "security": ["ApiKeyAuth"]}}
JSON, true, 512, JSON_THROW_ON_ERROR);
    }

    public function request(string $operationId, array $params = [], string $responseType = 'auto'): mixed
    {
        if ($this->closed) {
            throw new ClientException('Client is closed', null, $operationId);
        }
        $operation = self::$operations[$operationId] ?? null;
        if ($operation === null) {
            throw new ClientException('Unknown operation: ' . $operationId, null, $operationId);
        }
        if ($this->apiKey === '') {
            throw new ClientException('Crawlora API key is required', null, $operationId);
        }
        $payload = $this->requestBody($operation, $params);
        $url = $this->buildUrl($operation, $params);
        $headers = [
            'x-api-key: ' . $this->apiKey,
            'User-Agent: crawlora-formula1-php/0.1.0',
            'Accept: ' . (in_array('text/plain', $operation['produces'], true) ? 'application/json, text/plain' : 'application/json'),
        ];
        if ($payload !== null) {
            $headers[] = 'Content-Type: application/json';
        }
        try {
            [$status, $contentType, $body] = $this->send($url, $headers, $operationId, $operation['method'], $payload);
        } catch (CrawloraException $exception) {
            throw $exception;
        } catch (\Throwable $exception) {
            throw new NetworkException('Crawlora request failed: ' . $exception->getMessage(), null, $operationId, null, $exception);
        }
        if ($status < 200 || $status >= 300) {
            $class = $status >= 500 ? ServerException::class : ClientException::class;
            throw new $class('Crawlora returned HTTP ' . $status, $status, $operationId, $body);
        }
        return $this->parseResponse($body, $contentType, $operation, $params, $responseType);
    }

    public function close(): void
    {
        $this->closed = true;
    }

    public function isClosed(): bool
    {
        return $this->closed;
    }

    public function operationCount(): int
    {
        return self::OPERATION_COUNT;
    }

    public function operationIds(): array
    {
        return self::OPERATION_IDS;
    }

    public function operations(): array
    {
        return self::$operations;
    }

    public function driver(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("formula1-driver", $params, $responseType);
    }
    public function driver_grid(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("formula1-driver-grid", $params, $responseType);
    }
    public function driver_season_results(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("formula1-driver-season-results", $params, $responseType);
    }
    public function driver_standings(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("formula1-driver-standings", $params, $responseType);
    }
    public function fantasy_circuits(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("formula1-fantasy-circuits", $params, $responseType);
    }
    public function fantasy_player_stats(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("formula1-fantasy-player-stats", $params, $responseType);
    }
    public function fantasy_players(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("formula1-fantasy-players", $params, $responseType);
    }
    public function fantasy_reference(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("formula1-fantasy-reference", $params, $responseType);
    }
    public function fantasy_schedule(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("formula1-fantasy-schedule", $params, $responseType);
    }
    public function fantasy_translations(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("formula1-fantasy-translations", $params, $responseType);
    }
    public function filters(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("formula1-filters", $params, $responseType);
    }
    public function json_awards(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("formula1-json-awards", $params, $responseType);
    }
    public function json_constructors(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("formula1-json-constructors", $params, $responseType);
    }
    public function json_driver_assembly(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("formula1-json-driver-assembly", $params, $responseType);
    }
    public function json_drivers(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("formula1-json-drivers", $params, $responseType);
    }
    public function json_editorial(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("formula1-json-editorial", $params, $responseType);
    }
    public function json_event_tracker(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("formula1-json-event-tracker", $params, $responseType);
    }
    public function json_meeting_datasets(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("formula1-json-meeting-datasets", $params, $responseType);
    }
    public function json_meetings(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("formula1-json-meetings", $params, $responseType);
    }
    public function json_race_assembly(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("formula1-json-race-assembly", $params, $responseType);
    }
    public function json_results(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("formula1-json-results", $params, $responseType);
    }
    public function json_season_award(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("formula1-json-season-award", $params, $responseType);
    }
    public function json_team_assembly(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("formula1-json-team-assembly", $params, $responseType);
    }
    public function meetings(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("formula1-meetings", $params, $responseType);
    }
    public function race_calendar(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("formula1-race-calendar", $params, $responseType);
    }
    public function race_hub(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("formula1-race-hub", $params, $responseType);
    }
    public function season_awards(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("formula1-season-awards", $params, $responseType);
    }
    public function season_results(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("formula1-season-results", $params, $responseType);
    }
    public function seasons(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("formula1-seasons", $params, $responseType);
    }
    public function session_results(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("formula1-session-results", $params, $responseType);
    }
    public function team(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("formula1-team", $params, $responseType);
    }
    public function team_grid(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("formula1-team-grid", $params, $responseType);
    }
    public function team_season_results(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("formula1-team-season-results", $params, $responseType);
    }
    public function team_standings(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("formula1-team-standings", $params, $responseType);
    }

    /** POST operations take their JSON body under the body parameter name or "body". */
    private function requestBody(array $operation, array $params): ?string
    {
        $name = $operation['bodyParam'] ?? null;
        if ($name === null) {
            return null;
        }
        $value = $params[$name] ?? ($params['body'] ?? null);
        if ($value === null) {
            if ($operation['bodyRequired'] ?? false) {
                throw new ClientException('Missing request body: ' . $name, null, $operation['id']);
            }
            return null;
        }
        return is_string($value) ? $value : json_encode($value, JSON_THROW_ON_ERROR);
    }

    private function buildUrl(array $operation, array $params): string
    {
        $known = array_column($operation['params'], 'name');
        if (($operation['bodyParam'] ?? null) !== null) {
            $known[] = 'body';
        }
        $unknown = array_diff(array_keys($params), $known, ['response_type', '_response_type']);
        if ($unknown !== []) {
            throw new ClientException('Unknown parameters: ' . implode(', ', $unknown), null, $operation['id']);
        }
        $path = $operation['path'];
        foreach ($operation['params'] as $param) {
            if ($param['in'] !== 'path') {
                continue;
            }
            $name = $param['name'];
            if (!array_key_exists($name, $params) || $params[$name] === null) {
                throw new ClientException('Missing path parameter: ' . $name, null, $operation['id']);
            }
            $path = str_replace('{' . $name . '}', rawurlencode((string) $params[$name]), $path);
        }
        $pairs = [];
        foreach ($operation['queryParams'] as $param) {
            $name = $param['name'];
            $value = $params[$name] ?? ($param['default'] ?? null);
            if ($value === null) {
                if ($param['required'] ?? false) {
                    throw new ClientException('Missing query parameter: ' . $name, null, $operation['id']);
                }
                continue;
            }
            $enumValues = $param['enum'] ?? ($param['items']['enum'] ?? null);
            $values = is_array($value) ? $value : [$value];
            $invalidEnum = false;
            foreach ($values as $item) {
                if ($enumValues !== null && !in_array((string) $item, array_map('strval', $enumValues), true)) {
                    $invalidEnum = true;
                    break;
                }
            }
            if ($invalidEnum) {
                throw new ClientException('Invalid value for ' . $name, null, $operation['id']);
            }
            if (is_array($value)) {
                $format = $param['collectionFormat'] ?? 'csv';
                if ($format === 'multi') {
                    foreach ($value as $item) {
                        $pairs[] = [rawurlencode($name), rawurlencode($this->stringify($item))];
                    }
                } else {
                    $separator = ['csv' => ',', 'ssv' => ' ', 'tsv' => "\t", 'pipes' => '|'][$format] ?? ',';
                    $pairs[] = [rawurlencode($name), rawurlencode(implode($separator, array_map([$this, 'stringify'], $value)))];
                }
            } else {
                $pairs[] = [rawurlencode($name), rawurlencode($this->stringify($value))];
            }
        }
        $query = implode('&', array_map(static fn(array $pair): string => $pair[0] . '=' . $pair[1], $pairs));
        return $this->baseUrl . $path . ($query === '' ? '' : '?' . $query);
    }

    private function stringify(mixed $value): string
    {
        if (is_bool($value)) {
            return $value ? 'true' : 'false';
        }
        if (is_array($value)) {
            return json_encode($value, JSON_THROW_ON_ERROR);
        }
        return (string) $value;
    }

    private function send(string $url, array $headers, string $operationId, string $method = 'GET', ?string $payload = null): array
    {
        if ($this->transport !== null) {
            $result = $method === 'POST'
                ? ($this->transport)($url, $headers, $this->timeout, $method, $payload)
                : ($this->transport)($url, $headers, $this->timeout);
            return [(int) $result['status'], (string) ($result['content_type'] ?? ''), (string) ($result['body'] ?? '')];
        }
        $handle = curl_init($url);
        if ($handle === false) {
            throw new NetworkException('Could not initialize cURL', null, $operationId);
        }
        curl_setopt_array($handle, $method === 'POST' ? [
            CURLOPT_POST => true,
            CURLOPT_POSTFIELDS => $payload ?? '',
            CURLOPT_RETURNTRANSFER => true,
            CURLOPT_HTTPHEADER => $headers,
            CURLOPT_TIMEOUT_MS => (int) ($this->timeout * 1000),
            CURLOPT_CONNECTTIMEOUT_MS => (int) ($this->timeout * 1000),
        ] : [
            CURLOPT_HTTPGET => true,
            CURLOPT_RETURNTRANSFER => true,
            CURLOPT_HTTPHEADER => $headers,
            CURLOPT_TIMEOUT_MS => (int) ($this->timeout * 1000),
            CURLOPT_CONNECTTIMEOUT_MS => (int) ($this->timeout * 1000),
        ]);
        $body = curl_exec($handle);
        if ($body === false) {
            $message = curl_error($handle);
            curl_close($handle);
            throw new NetworkException('Crawlora request failed: ' . $message, null, $operationId);
        }
        $status = (int) curl_getinfo($handle, CURLINFO_RESPONSE_CODE);
        $contentType = (string) curl_getinfo($handle, CURLINFO_CONTENT_TYPE);
        curl_close($handle);
        return [$status, $contentType, (string) $body];
    }

    private function parseResponse(string $body, string $contentType, array $operation, array $params, string $responseType): mixed
    {
        if (!in_array($responseType, ['auto', 'json', 'text'], true)) {
            throw new ClientException('responseType must be auto, json, or text', null, $operation['id']);
        }
        $format = null;
        foreach ($operation['params'] as $param) {
            if ($param['name'] === 'format') {
                $format = $param;
                break;
            }
        }
        $textFormats = array_values(array_filter($format['enum'] ?? [], static fn($value): bool => !in_array(strtolower((string) $value), ['json', 'application/json'], true)));
        $rawFormat = isset($params['format']) && in_array((string) $params['format'], array_map('strval', $textFormats), true);
        $jsonFormat = isset($params['format']) && in_array(strtolower((string) $params['format']), ['json', 'application/json'], true);
        $isJson = $jsonFormat || stripos($contentType, 'json') !== false || $operation['produces'] === ['application/json'];
        if ($responseType === 'text' || $rawFormat || ($responseType === 'auto' && !$isJson)) {
            return $body;
        }
        try {
            return json_decode($body, true, 512, JSON_THROW_ON_ERROR);
        } catch (\JsonException $exception) {
            throw new CrawloraException('Invalid JSON response from Crawlora: ' . $exception->getMessage(), null, $operation['id'], $body, $exception);
        }
    }
}
