require "json"
require "net/http"
require "uri"

module Crawlora
  module Formula1
    module Errors
      class Error < StandardError
        attr_reader :status, :operation_id, :body

        def initialize(message, status: nil, operation_id: nil, body: nil)
          super(message)
          @status, @operation_id, @body = status, operation_id, body
        end
      end
      class ClientError < Error; end
      class ServerError < Error; end
      class NetworkError < Error; end
    end

    OPERATIONS = JSON.parse(<<~'JSON').freeze
      {"formula1-driver": {"bodyParam": null, "bodyRequired": false, "id": "formula1-driver", "method": "GET", "params": [{"description": "Driver profile slug from a season page or standings row, such as kimi-antonelli example(kimi-antonelli)", "in": "query", "name": "driver_slug", "required": true, "type": "string", "x-example": "kimi-antonelli"}], "path": "/formula1/driver", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "driver_slug", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "formula1-driver-grid": {"bodyParam": null, "bodyRequired": false, "id": "formula1-driver-grid", "method": "GET", "params": [], "path": "/formula1/driver-grid", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "formula1-driver-season-results": {"bodyParam": null, "bodyRequired": false, "id": "formula1-driver-season-results", "method": "GET", "params": [{"description": "Uppercase driver code from formula1-driver-standings, such as ANDANT01 example(ANDANT01)", "in": "query", "name": "driver_code", "required": true, "type": "string", "x-example": "ANDANT01"}, {"description": "Four-digit championship year, 1950 through the current season; defaults to the current season example(2026)", "in": "query", "name": "season", "type": "integer", "x-example": 2026}, {"description": "Driver profile slug used only in the upstream URL; a placeholder is used when omitted example(kimi-antonelli)", "in": "query", "name": "driver_slug", "type": "string", "x-example": "kimi-antonelli"}], "path": "/formula1/driver-season-results", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "driver_code", "required": true, "type": "string"}, {"in": "query", "name": "season", "type": "integer"}, {"in": "query", "name": "driver_slug", "type": "string"}], "security": ["ApiKeyAuth"]}, "formula1-driver-standings": {"bodyParam": null, "bodyRequired": false, "id": "formula1-driver-standings", "method": "GET", "params": [{"description": "Four-digit championship year, 1950 through the current season; defaults to the current season example(2026)", "in": "query", "name": "season", "type": "integer", "x-example": 2026}], "path": "/formula1/driver-standings", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "season", "type": "integer"}], "security": ["ApiKeyAuth"]}, "formula1-fantasy-circuits": {"bodyParam": null, "bodyRequired": false, "id": "formula1-fantasy-circuits", "method": "GET", "params": [], "path": "/formula1/fantasy/circuits", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "formula1-fantasy-player-stats": {"bodyParam": null, "bodyRequired": false, "id": "formula1-fantasy-player-stats", "method": "GET", "params": [{"description": "F1 Fantasy PlayerId of a driver or constructor, taken from formula1-fantasy-players", "in": "query", "maximum": 999999, "minimum": 1, "name": "player_id", "required": true, "type": "integer", "x-example": 18}], "path": "/formula1/fantasy/player-stats", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "player_id", "required": true, "type": "integer"}], "security": ["ApiKeyAuth"]}, "formula1-fantasy-players": {"bodyParam": null, "bodyRequired": false, "id": "formula1-fantasy-players", "method": "GET", "params": [{"description": "F1 Fantasy gameday id: one per race weekend, from 1 to the last published round (23 in 2026); discover ids with formula1-fantasy-schedule", "in": "query", "maximum": 99, "minimum": 1, "name": "gameday_id", "required": true, "type": "integer", "x-example": 1}], "path": "/formula1/fantasy/players", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "gameday_id", "required": true, "type": "integer"}], "security": ["ApiKeyAuth"]}, "formula1-fantasy-reference": {"bodyParam": null, "bodyRequired": false, "id": "formula1-fantasy-reference", "method": "GET", "params": [{"description": "Reference feed: boosters, constraints, countries, live-state, web-config, web-config-bundle, cloudinary, menu-items, partners, eos-config or mini-leagues", "enum": ["boosters", "constraints", "countries", "live-state", "web-config", "web-config-bundle", "cloudinary", "menu-items", "partners", "eos-config", "mini-leagues"], "in": "query", "name": "resource", "required": true, "type": "string", "x-example": "constraints"}], "path": "/formula1/fantasy/reference", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["boosters", "constraints", "countries", "live-state", "web-config", "web-config-bundle", "cloudinary", "menu-items", "partners", "eos-config", "mini-leagues"], "in": "query", "name": "resource", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "formula1-fantasy-schedule": {"bodyParam": null, "bodyRequired": false, "id": "formula1-fantasy-schedule", "method": "GET", "params": [{"description": "Schedule shape: sessions (flat fixture list, default) or combined (fixtures plus circuit configurations)", "enum": ["sessions", "combined"], "in": "query", "name": "view", "type": "string", "x-example": "sessions"}], "path": "/formula1/fantasy/schedule", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["sessions", "combined"], "in": "query", "name": "view", "type": "string"}], "security": ["ApiKeyAuth"]}, "formula1-fantasy-translations": {"bodyParam": null, "bodyRequired": false, "id": "formula1-fantasy-translations", "method": "GET", "params": [{"description": "Translation language: en (default), de, es, fr, it, nl or pt-br", "enum": ["en", "de", "es", "fr", "it", "nl", "pt-br"], "in": "query", "name": "language", "type": "string", "x-example": "en"}], "path": "/formula1/fantasy/translations", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["en", "de", "es", "fr", "it", "nl", "pt-br"], "in": "query", "name": "language", "type": "string"}], "security": ["ApiKeyAuth"]}, "formula1-filters": {"bodyParam": null, "bodyRequired": false, "id": "formula1-filters", "method": "GET", "params": [], "path": "/formula1/filters", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "formula1-json-awards": {"bodyParam": null, "bodyRequired": false, "id": "formula1-json-awards", "method": "GET", "params": [{"description": "Four-digit championship year, 1950 through next season example(2026)", "in": "query", "name": "season", "required": true, "type": "integer", "x-example": 2026}], "path": "/formula1/json/awards", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "season", "required": true, "type": "integer"}], "security": ["ApiKeyAuth"]}, "formula1-json-constructors": {"bodyParam": null, "bodyRequired": false, "id": "formula1-json-constructors", "method": "GET", "params": [{"description": "Four-digit championship year, 1950 through next season example(2026)", "in": "query", "name": "season", "required": true, "type": "integer", "x-example": 2026}], "path": "/formula1/json/constructors", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "season", "required": true, "type": "integer"}], "security": ["ApiKeyAuth"]}, "formula1-json-driver-assembly": {"bodyParam": null, "bodyRequired": false, "id": "formula1-json-driver-assembly", "method": "GET", "params": [{"description": "Alphanumeric driver reference from formula1-json-drivers, such as ALEALB01 example(ALEALB01)", "in": "query", "name": "reference", "type": "string", "x-example": "ALEALB01"}, {"description": "Driver identifier (lowercase letters and hyphens) such as alexander-albon example(alexander-albon)", "in": "query", "name": "identifier", "type": "string", "x-example": "alexander-albon"}], "path": "/formula1/json/driver-assembly", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "reference", "type": "string"}, {"in": "query", "name": "identifier", "type": "string"}], "security": ["ApiKeyAuth"]}, "formula1-json-drivers": {"bodyParam": null, "bodyRequired": false, "id": "formula1-json-drivers", "method": "GET", "params": [{"description": "Four-digit championship year, 1950 through next season example(2026)", "in": "query", "name": "season", "required": true, "type": "integer", "x-example": 2026}], "path": "/formula1/json/drivers", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "season", "required": true, "type": "integer"}], "security": ["ApiKeyAuth"]}, "formula1-json-editorial": {"bodyParam": null, "bodyRequired": false, "id": "formula1-json-editorial", "method": "GET", "params": [{"description": "Resource: events, driver-listing, constructor-listing, race-calendar or results-archive", "enum": ["events", "driver-listing", "constructor-listing", "race-calendar", "results-archive"], "in": "query", "name": "resource", "required": true, "type": "string", "x-example": "events"}, {"description": "Four-digit championship year; required for events, driver-listing, constructor-listing and results-archive, and not accepted for race-calendar example(2026)", "in": "query", "name": "season", "type": "integer", "x-example": 2026}], "path": "/formula1/json/editorial", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["events", "driver-listing", "constructor-listing", "race-calendar", "results-archive"], "in": "query", "name": "resource", "required": true, "type": "string"}, {"in": "query", "name": "season", "type": "integer"}], "security": ["ApiKeyAuth"]}, "formula1-json-event-tracker": {"bodyParam": null, "bodyRequired": false, "id": "formula1-json-event-tracker", "method": "GET", "params": [], "path": "/formula1/json/event-tracker", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "formula1-json-meeting-datasets": {"bodyParam": null, "bodyRequired": false, "id": "formula1-json-meeting-datasets", "method": "GET", "params": [{"description": "Four-digit championship year example(2026)", "in": "query", "name": "season", "required": true, "type": "integer", "x-example": 2026}, {"description": "Numeric meeting id from formula1-json-meetings example(1299)", "in": "query", "name": "meeting", "required": true, "type": "integer", "x-example": 1299}], "path": "/formula1/json/meeting-datasets", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "season", "required": true, "type": "integer"}, {"in": "query", "name": "meeting", "required": true, "type": "integer"}], "security": ["ApiKeyAuth"]}, "formula1-json-meetings": {"bodyParam": null, "bodyRequired": false, "id": "formula1-json-meetings", "method": "GET", "params": [{"description": "Four-digit championship year, 1950 through next season example(2026)", "in": "query", "name": "season", "required": true, "type": "integer", "x-example": 2026}], "path": "/formula1/json/meetings", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "season", "required": true, "type": "integer"}], "security": ["ApiKeyAuth"]}, "formula1-json-race-assembly": {"bodyParam": null, "bodyRequired": false, "id": "formula1-json-race-assembly", "method": "GET", "params": [{"description": "Numeric meeting id from formula1-json-meetings; use it alone example(1299)", "in": "query", "name": "meeting", "type": "integer", "x-example": 1299}, {"description": "Four-digit championship year for the season+identifier mode example(2026)", "in": "query", "name": "season", "type": "integer", "x-example": 2026}, {"description": "Race identifier (lowercase letters, numbers, hyphens) such as brazil; required with season example(brazil)", "in": "query", "name": "identifier", "type": "string", "x-example": "brazil"}], "path": "/formula1/json/race-assembly", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "meeting", "type": "integer"}, {"in": "query", "name": "season", "type": "integer"}, {"in": "query", "name": "identifier", "type": "string"}], "security": ["ApiKeyAuth"]}, "formula1-json-results": {"bodyParam": null, "bodyRequired": false, "id": "formula1-json-results", "method": "GET", "params": [{"description": "Numeric meeting id from formula1-json-meetings example(1299)", "in": "query", "name": "meeting", "required": true, "type": "integer", "x-example": 1299}, {"description": "Dataset: race, qualifying, starting-grid, pitstops, fastestlaps, sprint, sprint-grid, sprint-shootout or practice", "enum": ["race", "qualifying", "starting-grid", "pitstops", "fastestlaps", "sprint", "sprint-grid", "sprint-shootout", "practice"], "in": "query", "name": "dataset", "required": true, "type": "string", "x-example": "race"}, {"description": "Practice session, 1 to 3; required for the practice dataset and rejected for the others example(1)", "in": "query", "name": "session", "type": "integer", "x-example": 1}], "path": "/formula1/json/results", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "meeting", "required": true, "type": "integer"}, {"enum": ["race", "qualifying", "starting-grid", "pitstops", "fastestlaps", "sprint", "sprint-grid", "sprint-shootout", "practice"], "in": "query", "name": "dataset", "required": true, "type": "string"}, {"in": "query", "name": "session", "type": "integer"}], "security": ["ApiKeyAuth"]}, "formula1-json-season-award": {"bodyParam": null, "bodyRequired": false, "id": "formula1-json-season-award", "method": "GET", "params": [{"description": "Four-digit championship year example(2026)", "in": "query", "name": "season", "required": true, "type": "integer", "x-example": 2026}, {"description": "Award: fastest-laps, pole-positions, fastest-pit-stops or driver-of-the-day", "enum": ["fastest-laps", "pole-positions", "fastest-pit-stops", "driver-of-the-day"], "in": "query", "name": "award", "required": true, "type": "string", "x-example": "pole-positions"}], "path": "/formula1/json/season-award", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "season", "required": true, "type": "integer"}, {"enum": ["fastest-laps", "pole-positions", "fastest-pit-stops", "driver-of-the-day"], "in": "query", "name": "award", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "formula1-json-team-assembly": {"bodyParam": null, "bodyRequired": false, "id": "formula1-json-team-assembly", "method": "GET", "params": [{"description": "Numeric team key from the constructor listing, such as 543 example(543)", "in": "query", "name": "key", "type": "string", "x-example": "543"}, {"description": "Team identifier (lowercase letters, numbers and hyphens) such as mercedes example(mercedes)", "in": "query", "name": "identifier", "type": "string", "x-example": "mercedes"}], "path": "/formula1/json/team-assembly", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "key", "type": "string"}, {"in": "query", "name": "identifier", "type": "string"}], "security": ["ApiKeyAuth"]}, "formula1-meetings": {"bodyParam": null, "bodyRequired": false, "id": "formula1-meetings", "method": "GET", "params": [{"description": "Four-digit championship year, 1950 through the current season; defaults to the current season example(2026)", "in": "query", "name": "season", "type": "integer", "x-example": 2026}], "path": "/formula1/meetings", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "season", "type": "integer"}], "security": ["ApiKeyAuth"]}, "formula1-race-calendar": {"bodyParam": null, "bodyRequired": false, "id": "formula1-race-calendar", "method": "GET", "params": [{"description": "Four-digit championship year, 2018 through next season; defaults to the current season example(2026)", "in": "query", "name": "season", "type": "integer", "x-example": 2026}], "path": "/formula1/race-calendar", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "season", "type": "integer"}], "security": ["ApiKeyAuth"]}, "formula1-race-hub": {"bodyParam": null, "bodyRequired": false, "id": "formula1-race-hub", "method": "GET", "params": [{"description": "Race-hub event slug from formula1-race-calendar, such as brazil or united-arab-emirates example(brazil)", "in": "query", "name": "event_slug", "required": true, "type": "string", "x-example": "brazil"}, {"description": "Four-digit championship year, 2018 through next season; defaults to the current season example(2026)", "in": "query", "name": "season", "type": "integer", "x-example": 2026}], "path": "/formula1/race-hub", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "event_slug", "required": true, "type": "string"}, {"in": "query", "name": "season", "type": "integer"}], "security": ["ApiKeyAuth"]}, "formula1-season-awards": {"bodyParam": null, "bodyRequired": false, "id": "formula1-season-awards", "method": "GET", "params": [{"description": "Four-digit championship year, 1950 through the current season; defaults to the current season example(2026)", "in": "query", "name": "season", "type": "integer", "x-example": 2026}, {"description": "Season award: fastest-laps, pole-positions, fastest-pit-stops or driver-of-the-day", "enum": ["fastest-laps", "pole-positions", "fastest-pit-stops", "driver-of-the-day"], "in": "query", "name": "award", "required": true, "type": "string", "x-example": "pole-positions"}], "path": "/formula1/season-awards", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "season", "type": "integer"}, {"enum": ["fastest-laps", "pole-positions", "fastest-pit-stops", "driver-of-the-day"], "in": "query", "name": "award", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "formula1-season-results": {"bodyParam": null, "bodyRequired": false, "id": "formula1-season-results", "method": "GET", "params": [{"description": "Four-digit championship year, 1950 through the current season; defaults to the current season example(2026)", "in": "query", "name": "season", "type": "integer", "x-example": 2026}], "path": "/formula1/season-results", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "season", "type": "integer"}], "security": ["ApiKeyAuth"]}, "formula1-seasons": {"bodyParam": null, "bodyRequired": false, "id": "formula1-seasons", "method": "GET", "params": [], "path": "/formula1/seasons", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "formula1-session-results": {"bodyParam": null, "bodyRequired": false, "id": "formula1-session-results", "method": "GET", "params": [{"description": "Numeric meeting id from formula1-meetings, such as 1299 example(1299)", "in": "query", "name": "meeting_id", "required": true, "type": "integer", "x-example": 1299}, {"description": "Session view: race-result, qualifying, starting-grid, practice-1, practice-2, practice-3, pit-stop-summary, fastest-laps, sprint-results, sprint-grid or sprint-qualifying", "enum": ["race-result", "qualifying", "starting-grid", "practice-1", "practice-2", "practice-3", "pit-stop-summary", "fastest-laps", "sprint-results", "sprint-grid", "sprint-qualifying"], "in": "query", "name": "session", "required": true, "type": "string", "x-example": "race-result"}, {"description": "Four-digit season used in the upstream URL only; the meeting id selects the data. Defaults to the current season example(2026)", "in": "query", "name": "season", "type": "integer", "x-example": 2026}, {"description": "Results-archive slug used in the upstream URL only; the meeting id selects the data. Defaults to a fixed placeholder example(brazil)", "in": "query", "name": "meeting_slug", "type": "string", "x-example": "brazil"}], "path": "/formula1/session-results", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "meeting_id", "required": true, "type": "integer"}, {"enum": ["race-result", "qualifying", "starting-grid", "practice-1", "practice-2", "practice-3", "pit-stop-summary", "fastest-laps", "sprint-results", "sprint-grid", "sprint-qualifying"], "in": "query", "name": "session", "required": true, "type": "string"}, {"in": "query", "name": "season", "type": "integer"}, {"in": "query", "name": "meeting_slug", "type": "string"}], "security": ["ApiKeyAuth"]}, "formula1-team": {"bodyParam": null, "bodyRequired": false, "id": "formula1-team", "method": "GET", "params": [{"description": "Team profile slug from a season page or standings row, such as mercedes example(mercedes)", "in": "query", "name": "team_slug", "required": true, "type": "string", "x-example": "mercedes"}], "path": "/formula1/team", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "team_slug", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "formula1-team-grid": {"bodyParam": null, "bodyRequired": false, "id": "formula1-team-grid", "method": "GET", "params": [], "path": "/formula1/team-grid", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "formula1-team-season-results": {"bodyParam": null, "bodyRequired": false, "id": "formula1-team-season-results", "method": "GET", "params": [{"description": "Results-archive team value from formula1-team-standings, such as Mercedes or Williams-Renault; matched case-insensitively example(Mercedes)", "in": "query", "name": "team", "required": true, "type": "string", "x-example": "Mercedes"}, {"description": "Four-digit championship year, 1950 through the current season; defaults to the current season example(2026)", "in": "query", "name": "season", "type": "integer", "x-example": 2026}], "path": "/formula1/team-season-results", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "team", "required": true, "type": "string"}, {"in": "query", "name": "season", "type": "integer"}], "security": ["ApiKeyAuth"]}, "formula1-team-standings": {"bodyParam": null, "bodyRequired": false, "id": "formula1-team-standings", "method": "GET", "params": [{"description": "Four-digit championship year, 1950 through the current season; defaults to the current season example(2026)", "in": "query", "name": "season", "type": "integer", "x-example": 2026}], "path": "/formula1/team-standings", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "season", "type": "integer"}], "security": ["ApiKeyAuth"]}}
    JSON
    OPERATION_IDS = JSON.parse(<<~'JSON').freeze
      ["formula1-driver", "formula1-driver-grid", "formula1-driver-season-results", "formula1-driver-standings", "formula1-fantasy-circuits", "formula1-fantasy-player-stats", "formula1-fantasy-players", "formula1-fantasy-reference", "formula1-fantasy-schedule", "formula1-fantasy-translations", "formula1-filters", "formula1-json-awards", "formula1-json-constructors", "formula1-json-driver-assembly", "formula1-json-drivers", "formula1-json-editorial", "formula1-json-event-tracker", "formula1-json-meeting-datasets", "formula1-json-meetings", "formula1-json-race-assembly", "formula1-json-results", "formula1-json-season-award", "formula1-json-team-assembly", "formula1-meetings", "formula1-race-calendar", "formula1-race-hub", "formula1-season-awards", "formula1-season-results", "formula1-seasons", "formula1-session-results", "formula1-team", "formula1-team-grid", "formula1-team-season-results", "formula1-team-standings"]
    JSON
    OPERATION_COUNT = OPERATION_IDS.length

    class Client
      attr_reader :base_url

      def initialize(api_key: ENV["CRAWLORA_API_KEY"], base_url: "https://api.crawlora.net/api/v1", timeout: 30, user_agent: "crawlora-formula1-ruby/0.1.0", transport: nil)
        @api_key = api_key
        @base_url = base_url.to_s.sub(%r{/+$}, "")
        @timeout = Float(timeout)
        @user_agent = user_agent
        @transport = transport
        @closed = false
      end

      def request(operation_id, params = {}, response_type: :auto)
        raise Errors::ClientError, "client is closed" if @closed
        operation_id = operation_id.to_s
        operation = OPERATIONS[operation_id]
        raise Errors::ClientError.new("unknown operation: #{operation_id}", operation_id: operation_id) unless operation
        raise Errors::ClientError.new("Crawlora API key is required", operation_id: operation_id) if @api_key.nil? || @api_key.to_s.empty?
        normalized = params.each_with_object({}) { |(key, value), out| out[key.to_s] = value }
        payload = request_body(operation, normalized)
        url = build_url(operation, normalized)
        uri = URI.parse(url)
        request = operation["method"] == "POST" ? Net::HTTP::Post.new(uri) : Net::HTTP::Get.new(uri)
        unless payload.nil?
          request.body = payload
          request["Content-Type"] = "application/json"
        end
        request["x-api-key"] = @api_key
        request["User-Agent"] = @user_agent
        request["Accept"] = operation["produces"].include?("text/plain") ? "application/json, text/plain" : "application/json"
        begin
          if @transport
            response = if operation["method"] == "POST"
              @transport.call(url, request.to_hash, @timeout, "POST", payload)
            else
              @transport.call(url, request.to_hash, @timeout)
            end
            status = Integer(response.fetch(:status) { response.fetch("status") })
            body = response.fetch(:body) { response.fetch("body", "") }
            headers = response.fetch(:headers) { response.fetch("headers", {}) }
            content_type = headers["content-type"] || headers["Content-Type"]
          else
            http = Net::HTTP.new(uri.host, uri.port)
            http.use_ssl = uri.scheme == "https"
            http.open_timeout = @timeout
            http.read_timeout = @timeout
            response = http.start { |connection| connection.request(request) }
            status = response.code.to_i
            body = response.body
            content_type = response["content-type"]
          end
        rescue Timeout::Error, SocketError, SystemCallError, IOError, EOFError, Net::HTTPBadResponse, Net::ProtocolError, OpenSSL::SSL::SSLError => error
          raise Errors::NetworkError.new("Crawlora request failed: #{error.message}", operation_id: operation_id)
        end
        unless status >= 200 && status < 300
          klass = status >= 500 ? Errors::ServerError : Errors::ClientError
          raise klass.new("Crawlora returned HTTP #{status}", status: status, operation_id: operation_id, body: body)
        end
        parse_response(body, content_type, operation, normalized, response_type)
      end

      def close
        @closed = true
      end

      def closed?
        @closed
      end

      def with
        return self unless block_given?
        yield self
      ensure
        close if block_given?
      end

      def self.operation_count
        OPERATION_COUNT
      end

      def self.operation_ids
        OPERATION_IDS
      end

      def self.operations
        OPERATIONS
      end

            define_method('driver') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('formula1-driver', params, response_type: response_type)
      end
      define_method('driver_grid') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('formula1-driver-grid', params, response_type: response_type)
      end
      define_method('driver_season_results') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('formula1-driver-season-results', params, response_type: response_type)
      end
      define_method('driver_standings') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('formula1-driver-standings', params, response_type: response_type)
      end
      define_method('fantasy_circuits') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('formula1-fantasy-circuits', params, response_type: response_type)
      end
      define_method('fantasy_player_stats') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('formula1-fantasy-player-stats', params, response_type: response_type)
      end
      define_method('fantasy_players') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('formula1-fantasy-players', params, response_type: response_type)
      end
      define_method('fantasy_reference') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('formula1-fantasy-reference', params, response_type: response_type)
      end
      define_method('fantasy_schedule') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('formula1-fantasy-schedule', params, response_type: response_type)
      end
      define_method('fantasy_translations') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('formula1-fantasy-translations', params, response_type: response_type)
      end
      define_method('filters') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('formula1-filters', params, response_type: response_type)
      end
      define_method('json_awards') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('formula1-json-awards', params, response_type: response_type)
      end
      define_method('json_constructors') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('formula1-json-constructors', params, response_type: response_type)
      end
      define_method('json_driver_assembly') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('formula1-json-driver-assembly', params, response_type: response_type)
      end
      define_method('json_drivers') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('formula1-json-drivers', params, response_type: response_type)
      end
      define_method('json_editorial') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('formula1-json-editorial', params, response_type: response_type)
      end
      define_method('json_event_tracker') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('formula1-json-event-tracker', params, response_type: response_type)
      end
      define_method('json_meeting_datasets') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('formula1-json-meeting-datasets', params, response_type: response_type)
      end
      define_method('json_meetings') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('formula1-json-meetings', params, response_type: response_type)
      end
      define_method('json_race_assembly') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('formula1-json-race-assembly', params, response_type: response_type)
      end
      define_method('json_results') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('formula1-json-results', params, response_type: response_type)
      end
      define_method('json_season_award') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('formula1-json-season-award', params, response_type: response_type)
      end
      define_method('json_team_assembly') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('formula1-json-team-assembly', params, response_type: response_type)
      end
      define_method('meetings') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('formula1-meetings', params, response_type: response_type)
      end
      define_method('race_calendar') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('formula1-race-calendar', params, response_type: response_type)
      end
      define_method('race_hub') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('formula1-race-hub', params, response_type: response_type)
      end
      define_method('season_awards') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('formula1-season-awards', params, response_type: response_type)
      end
      define_method('season_results') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('formula1-season-results', params, response_type: response_type)
      end
      define_method('seasons') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('formula1-seasons', params, response_type: response_type)
      end
      define_method('session_results') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('formula1-session-results', params, response_type: response_type)
      end
      define_method('team') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('formula1-team', params, response_type: response_type)
      end
      define_method('team_grid') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('formula1-team-grid', params, response_type: response_type)
      end
      define_method('team_season_results') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('formula1-team-season-results', params, response_type: response_type)
      end
      define_method('team_standings') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('formula1-team-standings', params, response_type: response_type)
      end

      private

      # POST operations take their JSON body under the body parameter name or "body".
      def request_body(operation, params)
        name = operation["bodyParam"]
        return nil if name.nil?
        value = params.key?(name) ? params[name] : params["body"]
        if value.nil?
          raise Errors::ClientError.new("missing request body: #{name}", operation_id: operation["id"]) if operation["bodyRequired"]
          return nil
        end
        value.is_a?(String) ? value : JSON.generate(value)
      end

      def build_url(operation, params)
        known = operation["params"].map { |param| param["name"] }
        known << "body" if operation["bodyParam"]
        unknown = params.keys - known
        raise Errors::ClientError.new("unknown parameters: #{unknown.join(', ')}", operation_id: operation["id"]) unless unknown.empty?
        path = operation["path"].dup
        operation["params"].select { |param| param["in"] == "path" }.each do |param|
          value = params[param["name"]]
          raise Errors::ClientError.new("missing path parameter: #{param['name']}", operation_id: operation["id"]) if value.nil?
          path.sub!("{" + param["name"] + "}", percent_encode(value.to_s))
        end
        pairs = []
        operation["queryParams"].each do |param|
          name = param["name"]
          value = params.key?(name) ? params[name] : param["default"]
          if value.nil?
            raise Errors::ClientError.new("missing query parameter: #{name}", operation_id: operation["id"]) if param["required"]
            next
          end
          enum_values = param["enum"] || (param["items"] && param["items"]["enum"])
          if enum_values && !(value.is_a?(Array) ? value : [value]).all? { |item| enum_values.map(&:to_s).include?(item.to_s) }
            raise Errors::ClientError.new("invalid value for #{name}", operation_id: operation["id"])
          end
          if value.is_a?(Array)
            format = param["collectionFormat"] || "csv"
            if format == "multi"
              value.each { |item| pairs << [name, scalar(item)] }
            else
              separator = {"csv" => ",", "ssv" => " ", "tsv" => "\t", "pipes" => "|"}[format] || ","
              pairs << [name, value.map { |item| scalar(item) }.join(separator)]
            end
          else
            pairs << [name, scalar(value)]
          end
        end
        query = pairs.map { |name, value| "#{percent_encode(name)}=#{percent_encode(value)}" }.join("&")
        @base_url + path + (query.empty? ? "" : "?" + query)
      end

      def scalar(value)
        value == true ? "true" : (value == false ? "false" : value.to_s)
      end

      def percent_encode(value)
        URI::DEFAULT_PARSER.escape(value.to_s, /[^A-Za-z0-9\-._~]/)
      end

      def parse_response(body, content_type, operation, params, response_type)
        type = response_type.to_s
        raise Errors::ClientError.new("response_type must be auto, json, or text", operation_id: operation["id"]) unless %w[auto json text].include?(type)
        format = operation["params"].find { |param| param["name"] == "format" }
        text_formats = format && format["enum"] ? format["enum"].reject { |value| %w[json application/json].include?(value.to_s.downcase) } : []
        raw_format = params["format"] && text_formats.include?(params["format"].to_s)
        json_format = format && format["enum"] && format["enum"].any? { |value| %w[json application/json].include?(value.to_s.downcase) } && %w[json application/json].include?(params["format"].to_s.downcase)
        is_json = json_format || content_type.to_s.downcase.include?("json") || operation["produces"] == ["application/json"]
        return body if type == "text" || raw_format || (type == "auto" && !is_json)
        JSON.parse(body)
      rescue JSON::ParserError => error
        raise Errors::Error.new("invalid JSON response from Crawlora: #{error.message}", operation_id: operation["id"], body: body)
      end

      public
    end
  end
end
