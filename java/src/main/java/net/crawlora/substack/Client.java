package net.crawlora.substack;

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

/** Client for the Substack endpoints hosted by Crawlora. */
public final class Client implements AutoCloseable {
    public static final String DEFAULT_BASE_URL = "https://api.crawlora.net/api/v1";
    public static final int OPERATION_COUNT = 19;
    public static final List<String> OPERATION_IDS = List.of(
            "substack-categories",
            "substack-category",
            "substack-explore",
            "substack-leaderboard",
            "substack-note",
            "substack-note-replies",
            "substack-note-restacks",
            "substack-notes",
            "substack-notes-tabs",
            "substack-post",
            "substack-publication",
            "substack-publication-contributors",
            "substack-publication-posts",
            "substack-publication-recommendations",
            "substack-search",
            "substack-user",
            "substack-user-activity",
            "substack-user-connections",
            "substack-user-search"
    );

    private static final Map<String, Operation> OPERATIONS;
    static {
        Map<String, Operation> operations = new LinkedHashMap<>();
        operations.put("substack-categories", new Operation("substack-categories", "GET", "/substack/categories", Map.of(), List.of("application/json")));
        operations.put("substack-category", new Operation("substack-category", "GET", "/substack/category", Map.ofEntries(Map.entry("category_id", new Param("category_id", "query", true, "string", List.of(), "csv")), Map.entry("type", new Param("type", "query", false, "string", List.of("paid", "free"), "csv")), Map.entry("page", new Param("page", "query", false, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("substack-explore", new Operation("substack-explore", "GET", "/substack/explore", Map.ofEntries(Map.entry("tab", new Param("tab", "query", false, "string", List.of(), "csv")), Map.entry("type", new Param("type", "query", false, "string", List.of("base", "secondary", "category"), "csv")), Map.entry("cursor", new Param("cursor", "query", false, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("substack-leaderboard", new Operation("substack-leaderboard", "GET", "/substack/leaderboard", Map.ofEntries(Map.entry("category_id", new Param("category_id", "query", true, "string", List.of(), "csv")), Map.entry("type", new Param("type", "query", false, "string", List.of("trending", "paid", "all"), "csv")), Map.entry("page", new Param("page", "query", false, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("substack-note", new Operation("substack-note", "GET", "/substack/note", Map.ofEntries(Map.entry("note_id", new Param("note_id", "query", true, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("substack-note-replies", new Operation("substack-note-replies", "GET", "/substack/note/replies", Map.ofEntries(Map.entry("note_id", new Param("note_id", "query", true, "integer", List.of(), "csv")), Map.entry("cursor", new Param("cursor", "query", false, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("substack-note-restacks", new Operation("substack-note-restacks", "GET", "/substack/note/restacks", Map.ofEntries(Map.entry("note_id", new Param("note_id", "query", true, "integer", List.of(), "csv")), Map.entry("cursor", new Param("cursor", "query", false, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("substack-notes", new Operation("substack-notes", "GET", "/substack/notes", Map.ofEntries(Map.entry("tab", new Param("tab", "query", false, "string", List.of(), "csv")), Map.entry("type", new Param("type", "query", false, "string", List.of("base", "secondary", "category"), "csv")), Map.entry("cursor", new Param("cursor", "query", false, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("substack-notes-tabs", new Operation("substack-notes-tabs", "GET", "/substack/notes/tabs", Map.ofEntries(Map.entry("surface", new Param("surface", "query", false, "string", List.of("feed", "explore"), "csv"))), List.of("application/json")));
        operations.put("substack-post", new Operation("substack-post", "GET", "/substack/post", Map.ofEntries(Map.entry("publication", new Param("publication", "query", true, "string", List.of(), "csv")), Map.entry("slug", new Param("slug", "query", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("substack-publication", new Operation("substack-publication", "GET", "/substack/publication", Map.ofEntries(Map.entry("publication", new Param("publication", "query", false, "string", List.of(), "csv")), Map.entry("publication_id", new Param("publication_id", "query", false, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("substack-publication-contributors", new Operation("substack-publication-contributors", "GET", "/substack/publication/contributors", Map.ofEntries(Map.entry("publication", new Param("publication", "query", true, "string", List.of(), "csv")), Map.entry("page", new Param("page", "query", false, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("substack-publication-posts", new Operation("substack-publication-posts", "GET", "/substack/publication/posts", Map.ofEntries(Map.entry("publication", new Param("publication", "query", true, "string", List.of(), "csv")), Map.entry("search", new Param("search", "query", false, "string", List.of(), "csv")), Map.entry("sort", new Param("sort", "query", false, "string", List.of("new", "top", "community"), "csv")), Map.entry("offset", new Param("offset", "query", false, "integer", List.of(), "csv")), Map.entry("limit", new Param("limit", "query", false, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("substack-publication-recommendations", new Operation("substack-publication-recommendations", "GET", "/substack/publication/recommendations", Map.ofEntries(Map.entry("publication_id", new Param("publication_id", "query", true, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("substack-search", new Operation("substack-search", "GET", "/substack/search", Map.ofEntries(Map.entry("query", new Param("query", "query", true, "string", List.of(), "csv")), Map.entry("page", new Param("page", "query", false, "integer", List.of(), "csv")), Map.entry("focus_publication_id", new Param("focus_publication_id", "query", false, "integer", List.of(), "csv")), Map.entry("focus_limit", new Param("focus_limit", "query", false, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("substack-user", new Operation("substack-user", "GET", "/substack/user", Map.ofEntries(Map.entry("handle", new Param("handle", "query", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("substack-user-activity", new Operation("substack-user-activity", "GET", "/substack/user/activity", Map.ofEntries(Map.entry("user_id", new Param("user_id", "query", true, "integer", List.of(), "csv")), Map.entry("types", new Param("types", "query", false, "string", List.of(), "csv")), Map.entry("cursor", new Param("cursor", "query", false, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("substack-user-connections", new Operation("substack-user-connections", "GET", "/substack/user/connections", Map.ofEntries(Map.entry("user_id", new Param("user_id", "query", true, "integer", List.of(), "csv")), Map.entry("list", new Param("list", "query", false, "string", List.of("followers", "following", "subscribers"), "csv"))), List.of("application/json")));
        operations.put("substack-user-search", new Operation("substack-user-search", "GET", "/substack/user/search", Map.ofEntries(Map.entry("query", new Param("query", "query", true, "string", List.of(), "csv")), Map.entry("page", new Param("page", "query", false, "integer", List.of(), "csv"))), List.of("application/json")));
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
        if (operation == null) throw new IllegalArgumentException("unknown Substack operation: " + operationId);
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

    public Object categories(Map<String, ?> params) { return request("substack-categories", params); }
    public Object category(Map<String, ?> params) { return request("substack-category", params); }
    public Object explore(Map<String, ?> params) { return request("substack-explore", params); }
    public Object leaderboard(Map<String, ?> params) { return request("substack-leaderboard", params); }
    public Object note(Map<String, ?> params) { return request("substack-note", params); }
    public Object noteReplies(Map<String, ?> params) { return request("substack-note-replies", params); }
    public Object noteRestacks(Map<String, ?> params) { return request("substack-note-restacks", params); }
    public Object notes(Map<String, ?> params) { return request("substack-notes", params); }
    public Object notesTabs(Map<String, ?> params) { return request("substack-notes-tabs", params); }
    public Object post(Map<String, ?> params) { return request("substack-post", params); }
    public Object publication(Map<String, ?> params) { return request("substack-publication", params); }
    public Object publicationContributors(Map<String, ?> params) { return request("substack-publication-contributors", params); }
    public Object publicationPosts(Map<String, ?> params) { return request("substack-publication-posts", params); }
    public Object publicationRecommendations(Map<String, ?> params) { return request("substack-publication-recommendations", params); }
    public Object search(Map<String, ?> params) { return request("substack-search", params); }
    public Object user(Map<String, ?> params) { return request("substack-user", params); }
    public Object userActivity(Map<String, ?> params) { return request("substack-user-activity", params); }
    public Object userConnections(Map<String, ?> params) { return request("substack-user-connections", params); }
    public Object userSearch(Map<String, ?> params) { return request("substack-user-search", params); }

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
