package net.crawlora.formula1;

import net.crawlora.Json;

import java.io.IOException;
import java.net.URI;
import java.net.URLEncoder;
import java.net.http.HttpClient;
import java.net.http.HttpRequest;
import java.net.http.HttpResponse;
import java.nio.charset.StandardCharsets;
import java.time.Duration;
import java.util.ArrayList;
import java.util.Collections;
import java.util.LinkedHashMap;
import java.util.List;
import java.util.Map;
import java.util.Objects;
import java.util.Set;
import java.util.TreeSet;

/** Client for the Formula 1 endpoints hosted by Crawlora. */
public final class Client implements AutoCloseable {
    public static final String DEFAULT_BASE_URL = "https://api.crawlora.net/api/v1";
    public static final int OPERATION_COUNT = 34;
    public static final List<String> OPERATION_IDS = List.of(
            "formula1-driver",
            "formula1-driver-grid",
            "formula1-driver-season-results",
            "formula1-driver-standings",
            "formula1-fantasy-circuits",
            "formula1-fantasy-player-stats",
            "formula1-fantasy-players",
            "formula1-fantasy-reference",
            "formula1-fantasy-schedule",
            "formula1-fantasy-translations",
            "formula1-filters",
            "formula1-json-awards",
            "formula1-json-constructors",
            "formula1-json-driver-assembly",
            "formula1-json-drivers",
            "formula1-json-editorial",
            "formula1-json-event-tracker",
            "formula1-json-meeting-datasets",
            "formula1-json-meetings",
            "formula1-json-race-assembly",
            "formula1-json-results",
            "formula1-json-season-award",
            "formula1-json-team-assembly",
            "formula1-meetings",
            "formula1-race-calendar",
            "formula1-race-hub",
            "formula1-season-awards",
            "formula1-season-results",
            "formula1-seasons",
            "formula1-session-results",
            "formula1-team",
            "formula1-team-grid",
            "formula1-team-season-results",
            "formula1-team-standings"
    );

    private static final Map<String, Operation> OPERATIONS;
    static {
        Map<String, Operation> operations = new LinkedHashMap<>();
        operations.put("formula1-driver", new Operation("formula1-driver", "GET", "/formula1/driver", Map.ofEntries(Map.entry("driver_slug", new Param("driver_slug", "query", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("formula1-driver-grid", new Operation("formula1-driver-grid", "GET", "/formula1/driver-grid", Map.of(), List.of("application/json")));
        operations.put("formula1-driver-season-results", new Operation("formula1-driver-season-results", "GET", "/formula1/driver-season-results", Map.ofEntries(Map.entry("driver_code", new Param("driver_code", "query", true, "string", List.of(), "csv")), Map.entry("season", new Param("season", "query", false, "integer", List.of(), "csv")), Map.entry("driver_slug", new Param("driver_slug", "query", false, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("formula1-driver-standings", new Operation("formula1-driver-standings", "GET", "/formula1/driver-standings", Map.ofEntries(Map.entry("season", new Param("season", "query", false, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("formula1-fantasy-circuits", new Operation("formula1-fantasy-circuits", "GET", "/formula1/fantasy/circuits", Map.of(), List.of("application/json")));
        operations.put("formula1-fantasy-player-stats", new Operation("formula1-fantasy-player-stats", "GET", "/formula1/fantasy/player-stats", Map.ofEntries(Map.entry("player_id", new Param("player_id", "query", true, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("formula1-fantasy-players", new Operation("formula1-fantasy-players", "GET", "/formula1/fantasy/players", Map.ofEntries(Map.entry("gameday_id", new Param("gameday_id", "query", true, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("formula1-fantasy-reference", new Operation("formula1-fantasy-reference", "GET", "/formula1/fantasy/reference", Map.ofEntries(Map.entry("resource", new Param("resource", "query", true, "string", List.of("boosters", "constraints", "countries", "live-state", "web-config", "web-config-bundle", "cloudinary", "menu-items", "partners", "eos-config", "mini-leagues"), "csv"))), List.of("application/json")));
        operations.put("formula1-fantasy-schedule", new Operation("formula1-fantasy-schedule", "GET", "/formula1/fantasy/schedule", Map.ofEntries(Map.entry("view", new Param("view", "query", false, "string", List.of("sessions", "combined"), "csv"))), List.of("application/json")));
        operations.put("formula1-fantasy-translations", new Operation("formula1-fantasy-translations", "GET", "/formula1/fantasy/translations", Map.ofEntries(Map.entry("language", new Param("language", "query", false, "string", List.of("en", "de", "es", "fr", "it", "nl", "pt-br"), "csv"))), List.of("application/json")));
        operations.put("formula1-filters", new Operation("formula1-filters", "GET", "/formula1/filters", Map.of(), List.of("application/json")));
        operations.put("formula1-json-awards", new Operation("formula1-json-awards", "GET", "/formula1/json/awards", Map.ofEntries(Map.entry("season", new Param("season", "query", true, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("formula1-json-constructors", new Operation("formula1-json-constructors", "GET", "/formula1/json/constructors", Map.ofEntries(Map.entry("season", new Param("season", "query", true, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("formula1-json-driver-assembly", new Operation("formula1-json-driver-assembly", "GET", "/formula1/json/driver-assembly", Map.ofEntries(Map.entry("reference", new Param("reference", "query", false, "string", List.of(), "csv")), Map.entry("identifier", new Param("identifier", "query", false, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("formula1-json-drivers", new Operation("formula1-json-drivers", "GET", "/formula1/json/drivers", Map.ofEntries(Map.entry("season", new Param("season", "query", true, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("formula1-json-editorial", new Operation("formula1-json-editorial", "GET", "/formula1/json/editorial", Map.ofEntries(Map.entry("resource", new Param("resource", "query", true, "string", List.of("events", "driver-listing", "constructor-listing", "race-calendar", "results-archive"), "csv")), Map.entry("season", new Param("season", "query", false, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("formula1-json-event-tracker", new Operation("formula1-json-event-tracker", "GET", "/formula1/json/event-tracker", Map.of(), List.of("application/json")));
        operations.put("formula1-json-meeting-datasets", new Operation("formula1-json-meeting-datasets", "GET", "/formula1/json/meeting-datasets", Map.ofEntries(Map.entry("season", new Param("season", "query", true, "integer", List.of(), "csv")), Map.entry("meeting", new Param("meeting", "query", true, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("formula1-json-meetings", new Operation("formula1-json-meetings", "GET", "/formula1/json/meetings", Map.ofEntries(Map.entry("season", new Param("season", "query", true, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("formula1-json-race-assembly", new Operation("formula1-json-race-assembly", "GET", "/formula1/json/race-assembly", Map.ofEntries(Map.entry("meeting", new Param("meeting", "query", false, "integer", List.of(), "csv")), Map.entry("season", new Param("season", "query", false, "integer", List.of(), "csv")), Map.entry("identifier", new Param("identifier", "query", false, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("formula1-json-results", new Operation("formula1-json-results", "GET", "/formula1/json/results", Map.ofEntries(Map.entry("meeting", new Param("meeting", "query", true, "integer", List.of(), "csv")), Map.entry("dataset", new Param("dataset", "query", true, "string", List.of("race", "qualifying", "starting-grid", "pitstops", "fastestlaps", "sprint", "sprint-grid", "sprint-shootout", "practice"), "csv")), Map.entry("session", new Param("session", "query", false, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("formula1-json-season-award", new Operation("formula1-json-season-award", "GET", "/formula1/json/season-award", Map.ofEntries(Map.entry("season", new Param("season", "query", true, "integer", List.of(), "csv")), Map.entry("award", new Param("award", "query", true, "string", List.of("fastest-laps", "pole-positions", "fastest-pit-stops", "driver-of-the-day"), "csv"))), List.of("application/json")));
        operations.put("formula1-json-team-assembly", new Operation("formula1-json-team-assembly", "GET", "/formula1/json/team-assembly", Map.ofEntries(Map.entry("key", new Param("key", "query", false, "string", List.of(), "csv")), Map.entry("identifier", new Param("identifier", "query", false, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("formula1-meetings", new Operation("formula1-meetings", "GET", "/formula1/meetings", Map.ofEntries(Map.entry("season", new Param("season", "query", false, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("formula1-race-calendar", new Operation("formula1-race-calendar", "GET", "/formula1/race-calendar", Map.ofEntries(Map.entry("season", new Param("season", "query", false, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("formula1-race-hub", new Operation("formula1-race-hub", "GET", "/formula1/race-hub", Map.ofEntries(Map.entry("event_slug", new Param("event_slug", "query", true, "string", List.of(), "csv")), Map.entry("season", new Param("season", "query", false, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("formula1-season-awards", new Operation("formula1-season-awards", "GET", "/formula1/season-awards", Map.ofEntries(Map.entry("season", new Param("season", "query", false, "integer", List.of(), "csv")), Map.entry("award", new Param("award", "query", true, "string", List.of("fastest-laps", "pole-positions", "fastest-pit-stops", "driver-of-the-day"), "csv"))), List.of("application/json")));
        operations.put("formula1-season-results", new Operation("formula1-season-results", "GET", "/formula1/season-results", Map.ofEntries(Map.entry("season", new Param("season", "query", false, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("formula1-seasons", new Operation("formula1-seasons", "GET", "/formula1/seasons", Map.of(), List.of("application/json")));
        operations.put("formula1-session-results", new Operation("formula1-session-results", "GET", "/formula1/session-results", Map.ofEntries(Map.entry("meeting_id", new Param("meeting_id", "query", true, "integer", List.of(), "csv")), Map.entry("session", new Param("session", "query", true, "string", List.of("race-result", "qualifying", "starting-grid", "practice-1", "practice-2", "practice-3", "pit-stop-summary", "fastest-laps", "sprint-results", "sprint-grid", "sprint-qualifying"), "csv")), Map.entry("season", new Param("season", "query", false, "integer", List.of(), "csv")), Map.entry("meeting_slug", new Param("meeting_slug", "query", false, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("formula1-team", new Operation("formula1-team", "GET", "/formula1/team", Map.ofEntries(Map.entry("team_slug", new Param("team_slug", "query", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("formula1-team-grid", new Operation("formula1-team-grid", "GET", "/formula1/team-grid", Map.of(), List.of("application/json")));
        operations.put("formula1-team-season-results", new Operation("formula1-team-season-results", "GET", "/formula1/team-season-results", Map.ofEntries(Map.entry("team", new Param("team", "query", true, "string", List.of(), "csv")), Map.entry("season", new Param("season", "query", false, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("formula1-team-standings", new Operation("formula1-team-standings", "GET", "/formula1/team-standings", Map.ofEntries(Map.entry("season", new Param("season", "query", false, "integer", List.of(), "csv"))), List.of("application/json")));
        OPERATIONS = Collections.unmodifiableMap(operations);
    }

    private final String apiKey;
    private final String baseUrl;
    private final Duration timeout;
    private final HttpClient http;
    private volatile boolean closed;

    /** Create a client using Crawlora's hosted API and the default 30 second timeout. */
    public Client(String apiKey) {
        this(apiKey, DEFAULT_BASE_URL, Duration.ofSeconds(30));
    }

    /** Create a client with an explicit hosted API base URL and request timeout. */
    public Client(String apiKey, String baseUrl, Duration timeout) {
        if (apiKey == null || apiKey.isBlank()) throw new IllegalArgumentException("apiKey is required");
        if (baseUrl == null || baseUrl.isBlank()) throw new IllegalArgumentException("baseUrl is required");
        this.apiKey = apiKey;
        this.baseUrl = baseUrl.replaceAll("/+$", "");
        this.timeout = Objects.requireNonNull(timeout, "timeout");
        if (timeout.isZero() || timeout.isNegative()) throw new IllegalArgumentException("timeout must be positive");
        this.http = HttpClient.newBuilder().connectTimeout(timeout).build();
    }

    public String getBaseUrl() { return baseUrl; }
    public Duration getTimeout() { return timeout; }
    public int getOperationCount() { return OPERATION_COUNT; }
    public List<String> getOperationIds() { return OPERATION_IDS; }
    public static Map<String, Operation> operations() { return OPERATIONS; }

    /** Dispatch a selected operation by id. Parameters use the exact OpenAPI names. */
    public Object request(String operationId, Map<String, ?> params) {
        if (closed) throw new IllegalStateException("client is closed");
        Operation operation = OPERATIONS.get(operationId);
        if (operation == null) throw new IllegalArgumentException("unknown Formula 1 operation: " + operationId);
        Map<String, ?> values = params == null ? Map.of() : params;
        boolean post = operation.method().equals("POST");
        boolean hasBodyParam = !operation.bodyParam().isEmpty();
        Set<String> unknown = new TreeSet<>(values.keySet());
        unknown.removeAll(operation.params().keySet());
        // POST operations take their JSON body under the body parameter name or "body".
        if (hasBodyParam) {
            unknown.remove("body");
            unknown.remove(operation.bodyParam());
        }
        if (!unknown.isEmpty()) throw new IllegalArgumentException("unknown parameters for " + operationId + ": " + unknown);

        String path = operation.path();
        List<Map.Entry<String, String>> query = new ArrayList<>();
        for (Param param : operation.params().values()) {
            Object value = values.get(param.name());
            if (value == null) {
                if (param.required()) throw new IllegalArgumentException("missing required parameter: " + param.name());
                continue;
            }
            validateEnum(param, value);
            if (param.location().equals("path")) {
                path = path.replace("{" + param.name() + "}", pathEncode(value.toString()));
            } else {
                addQuery(query, param, value);
            }
        }
        if (path.matches(".*\\{[^}]+}.*")) throw new IllegalArgumentException("missing path parameter for " + operationId);
        StringBuilder url = new StringBuilder(baseUrl).append(path);
        for (int i = 0; i < query.size(); i++) {
            url.append(i == 0 ? '?' : '&').append(queryEncode(query.get(i).getKey()))
                    .append('=').append(queryEncode(query.get(i).getValue()));
        }
        HttpRequest.Builder builder = HttpRequest.newBuilder(URI.create(url.toString()))
                .timeout(timeout)
                .header("x-api-key", apiKey)
                .header("Accept", acceptHeader(operation));
        if (hasBodyParam) {
            Object body = values.get(operation.bodyParam());
            if (body == null) body = values.get("body");
            if (body == null) throw new IllegalArgumentException("missing request body for " + operationId);
            String payload = body instanceof String text ? text : Json.write(body);
            builder.header("Content-Type", "application/json")
                    .POST(HttpRequest.BodyPublishers.ofString(payload, StandardCharsets.UTF_8));
        } else if (post) {
            builder.POST(HttpRequest.BodyPublishers.noBody());
        } else {
            builder.GET();
        }
        HttpRequest request = builder.build();
        try {
            HttpResponse<String> response = http.send(request, HttpResponse.BodyHandlers.ofString(StandardCharsets.UTF_8));
            String body = response.body();
            String contentType = response.headers().firstValue("content-type").orElse("").toLowerCase();
            Object parsed = body;
            if (contentType.contains("application/json") && !body.isEmpty()) {
                try { parsed = Json.parse(body); }
                catch (RuntimeException error) { throw new CrawloraException("Crawlora returned invalid JSON", error); }
            }
            if (response.statusCode() < 200 || response.statusCode() >= 300) {
                String message = "Crawlora request failed with HTTP " + response.statusCode();
                if (parsed instanceof Map<?, ?> map && map.get("msg") != null) message = map.get("msg").toString();
                throw new CrawloraException(message, response.statusCode(), parsed);
            }
            return parsed;
        } catch (InterruptedException error) {
            Thread.currentThread().interrupt();
            throw new CrawloraException("Crawlora request interrupted", error);
        } catch (IOException error) {
            throw new CrawloraException("Crawlora network request failed", error);
        }
    }

    public Object driver(Map<String, ?> params) { return request("formula1-driver", params); }
    public Object driverGrid(Map<String, ?> params) { return request("formula1-driver-grid", params); }
    public Object driverSeasonResults(Map<String, ?> params) { return request("formula1-driver-season-results", params); }
    public Object driverStandings(Map<String, ?> params) { return request("formula1-driver-standings", params); }
    public Object fantasyCircuits(Map<String, ?> params) { return request("formula1-fantasy-circuits", params); }
    public Object fantasyPlayerStats(Map<String, ?> params) { return request("formula1-fantasy-player-stats", params); }
    public Object fantasyPlayers(Map<String, ?> params) { return request("formula1-fantasy-players", params); }
    public Object fantasyReference(Map<String, ?> params) { return request("formula1-fantasy-reference", params); }
    public Object fantasySchedule(Map<String, ?> params) { return request("formula1-fantasy-schedule", params); }
    public Object fantasyTranslations(Map<String, ?> params) { return request("formula1-fantasy-translations", params); }
    public Object filters(Map<String, ?> params) { return request("formula1-filters", params); }
    public Object jsonAwards(Map<String, ?> params) { return request("formula1-json-awards", params); }
    public Object jsonConstructors(Map<String, ?> params) { return request("formula1-json-constructors", params); }
    public Object jsonDriverAssembly(Map<String, ?> params) { return request("formula1-json-driver-assembly", params); }
    public Object jsonDrivers(Map<String, ?> params) { return request("formula1-json-drivers", params); }
    public Object jsonEditorial(Map<String, ?> params) { return request("formula1-json-editorial", params); }
    public Object jsonEventTracker(Map<String, ?> params) { return request("formula1-json-event-tracker", params); }
    public Object jsonMeetingDatasets(Map<String, ?> params) { return request("formula1-json-meeting-datasets", params); }
    public Object jsonMeetings(Map<String, ?> params) { return request("formula1-json-meetings", params); }
    public Object jsonRaceAssembly(Map<String, ?> params) { return request("formula1-json-race-assembly", params); }
    public Object jsonResults(Map<String, ?> params) { return request("formula1-json-results", params); }
    public Object jsonSeasonAward(Map<String, ?> params) { return request("formula1-json-season-award", params); }
    public Object jsonTeamAssembly(Map<String, ?> params) { return request("formula1-json-team-assembly", params); }
    public Object meetings(Map<String, ?> params) { return request("formula1-meetings", params); }
    public Object raceCalendar(Map<String, ?> params) { return request("formula1-race-calendar", params); }
    public Object raceHub(Map<String, ?> params) { return request("formula1-race-hub", params); }
    public Object seasonAwards(Map<String, ?> params) { return request("formula1-season-awards", params); }
    public Object seasonResults(Map<String, ?> params) { return request("formula1-season-results", params); }
    public Object seasons(Map<String, ?> params) { return request("formula1-seasons", params); }
    public Object sessionResults(Map<String, ?> params) { return request("formula1-session-results", params); }
    public Object team(Map<String, ?> params) { return request("formula1-team", params); }
    public Object teamGrid(Map<String, ?> params) { return request("formula1-team-grid", params); }
    public Object teamSeasonResults(Map<String, ?> params) { return request("formula1-team-season-results", params); }
    public Object teamStandings(Map<String, ?> params) { return request("formula1-team-standings", params); }

    private static String acceptHeader(Operation operation) {
        return operation.produces().isEmpty() ? "application/json" : String.join(", ", operation.produces());
    }

    private static void validateEnum(Param param, Object value) {
        if (param.enumValues().isEmpty()) return;
        for (Object item : items(value)) {
            if (!param.enumValues().contains(String.valueOf(item))) {
                throw new IllegalArgumentException("invalid " + param.name() + ": expected one of " + param.enumValues());
            }
        }
    }

    private static void addQuery(List<Map.Entry<String, String>> query, Param param, Object value) {
        List<?> values = items(value);
        String delimiter = switch (param.collectionFormat()) {
            case "ssv" -> " ";
            case "tsv" -> "\t";
            case "pipes" -> "|";
            default -> ",";
        };
        if (value instanceof Iterable<?> || value.getClass().isArray()) {
            String joined = String.join(delimiter, values.stream().map(String::valueOf).toList());
            query.add(Map.entry(param.name(), joined));
        } else {
            query.add(Map.entry(param.name(), String.valueOf(value)));
        }
    }

    private static List<?> items(Object value) {
        if (value instanceof Iterable<?> iterable) {
            List<Object> result = new ArrayList<>();
            iterable.forEach(result::add);
            return result;
        }
        if (value != null && value.getClass().isArray()) {
            int length = java.lang.reflect.Array.getLength(value);
            List<Object> result = new ArrayList<>(length);
            for (int i = 0; i < length; i++) result.add(java.lang.reflect.Array.get(value, i));
            return result;
        }
        return List.of(value);
    }

    private static String pathEncode(String value) {
        return URLEncoder.encode(value, StandardCharsets.UTF_8).replace("+", "%20");
    }

    private static String queryEncode(String value) {
        return URLEncoder.encode(value, StandardCharsets.UTF_8);
    }

    @Override public void close() { closed = true; }
}
