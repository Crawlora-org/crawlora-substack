<?php

declare(strict_types=1);

namespace Crawlora\Substack;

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

    public const PLATFORM = 'substack';
    public const VERSION = '0.1.0';
    public const OPERATION_COUNT = 19;
    public const OPERATION_IDS = ["substack-categories", "substack-category", "substack-explore", "substack-leaderboard", "substack-note", "substack-note-replies", "substack-note-restacks", "substack-notes", "substack-notes-tabs", "substack-post", "substack-publication", "substack-publication-contributors", "substack-publication-posts", "substack-publication-recommendations", "substack-search", "substack-user", "substack-user-activity", "substack-user-connections", "substack-user-search"];

    public function __construct(?string $apiKey = null, string $baseUrl = 'https://api.crawlora.net/api/v1', float $timeout = 30.0, ?callable $transport = null)
    {
        $this->apiKey = $apiKey ?? (getenv('CRAWLORA_API_KEY') ?: '');
        $this->baseUrl = rtrim($baseUrl, '/');
        $this->timeout = $timeout;
        $this->transport = $transport === null ? null : \Closure::fromCallable($transport);
        self::$operations ??= json_decode(<<<'JSON'
{"substack-categories": {"bodyParam": null, "bodyRequired": false, "id": "substack-categories", "method": "GET", "params": [], "path": "/substack/categories", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "substack-category": {"bodyParam": null, "bodyRequired": false, "id": "substack-category", "method": "GET", "params": [{"description": "Category id from /substack/categories. Numeric for 32 categories, or the string podcast.", "in": "query", "name": "category_id", "required": true, "type": "string", "x-example": "4"}, {"default": "paid", "description": "Ranking to read", "enum": ["paid", "free"], "in": "query", "name": "type", "type": "string"}, {"default": 0, "description": "Zero-based page, 0-26", "in": "query", "name": "page", "type": "integer"}], "path": "/substack/category", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "category_id", "required": true, "type": "string"}, {"enum": ["paid", "free"], "in": "query", "name": "type", "type": "string"}, {"in": "query", "name": "page", "type": "integer"}], "security": ["ApiKeyAuth"]}, "substack-explore": {"bodyParam": null, "bodyRequired": false, "id": "substack-explore", "method": "GET", "params": [{"default": "explore", "description": "Explore tab id from the tabs endpoint with surface=explore", "in": "query", "name": "tab", "type": "string", "x-example": "explore"}, {"default": "base", "description": "Tab type", "enum": ["base", "secondary", "category"], "in": "query", "name": "type", "type": "string"}, {"description": "Opaque cursor from a previous response's next_cursor", "in": "query", "name": "cursor", "type": "string"}], "path": "/substack/explore", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "tab", "type": "string"}, {"enum": ["base", "secondary", "category"], "in": "query", "name": "type", "type": "string"}, {"in": "query", "name": "cursor", "type": "string"}], "security": ["ApiKeyAuth"]}, "substack-leaderboard": {"bodyParam": null, "bodyRequired": false, "id": "substack-leaderboard", "method": "GET", "params": [{"description": "Category id from /substack/categories with in_leaderboard true. Numeric, or the string ids podcast or bestseller.", "in": "query", "name": "category_id", "required": true, "type": "string", "x-example": "96"}, {"default": "trending", "description": "Ranking to read", "enum": ["trending", "paid", "all"], "in": "query", "name": "type", "type": "string"}, {"default": 0, "description": "Zero-based page, 0-25", "in": "query", "name": "page", "type": "integer"}], "path": "/substack/leaderboard", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "category_id", "required": true, "type": "string"}, {"enum": ["trending", "paid", "all"], "in": "query", "name": "type", "type": "string"}, {"in": "query", "name": "page", "type": "integer"}], "security": ["ApiKeyAuth"]}, "substack-note": {"bodyParam": null, "bodyRequired": false, "id": "substack-note", "method": "GET", "params": [{"description": "Numeric Note id", "in": "query", "name": "note_id", "required": true, "type": "integer", "x-example": 316240438}], "path": "/substack/note", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "note_id", "required": true, "type": "integer"}], "security": ["ApiKeyAuth"]}, "substack-note-replies": {"bodyParam": null, "bodyRequired": false, "id": "substack-note-replies", "method": "GET", "params": [{"description": "Numeric Note id", "in": "query", "name": "note_id", "required": true, "type": "integer", "x-example": 316240438}, {"description": "Opaque cursor from a previous response's next_cursor", "in": "query", "name": "cursor", "type": "string"}], "path": "/substack/note/replies", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "note_id", "required": true, "type": "integer"}, {"in": "query", "name": "cursor", "type": "string"}], "security": ["ApiKeyAuth"]}, "substack-note-restacks": {"bodyParam": null, "bodyRequired": false, "id": "substack-note-restacks", "method": "GET", "params": [{"description": "Numeric Note id", "in": "query", "name": "note_id", "required": true, "type": "integer", "x-example": 316240438}, {"description": "Opaque cursor from a previous response's next_cursor", "in": "query", "name": "cursor", "type": "string"}], "path": "/substack/note/restacks", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "note_id", "required": true, "type": "integer"}, {"in": "query", "name": "cursor", "type": "string"}], "security": ["ApiKeyAuth"]}, "substack-notes": {"bodyParam": null, "bodyRequired": false, "id": "substack-notes", "method": "GET", "params": [{"default": "for-you", "description": "Feed tab id from the Notes feed tabs endpoint", "in": "query", "name": "tab", "type": "string", "x-example": "for-you"}, {"default": "base", "description": "Tab type from the Notes feed tabs endpoint", "enum": ["base", "secondary", "category"], "in": "query", "name": "type", "type": "string"}, {"description": "Opaque cursor from a previous response's next_cursor", "in": "query", "name": "cursor", "type": "string"}], "path": "/substack/notes", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "tab", "type": "string"}, {"enum": ["base", "secondary", "category"], "in": "query", "name": "type", "type": "string"}, {"in": "query", "name": "cursor", "type": "string"}], "security": ["ApiKeyAuth"]}, "substack-notes-tabs": {"bodyParam": null, "bodyRequired": false, "id": "substack-notes-tabs", "method": "GET", "params": [{"default": "feed", "description": "Which surface's tabs to list", "enum": ["feed", "explore"], "in": "query", "name": "surface", "type": "string"}], "path": "/substack/notes/tabs", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["feed", "explore"], "in": "query", "name": "surface", "type": "string"}], "security": ["ApiKeyAuth"]}, "substack-post": {"bodyParam": null, "bodyRequired": false, "id": "substack-post", "method": "GET", "params": [{"description": "Publication subdomain or custom domain", "in": "query", "name": "publication", "required": true, "type": "string", "x-example": "semianalysis"}, {"description": "Post slug, the trailing path segment of the post URL", "in": "query", "name": "slug", "required": true, "type": "string", "x-example": "koreas-trillion-dollar-sovereign"}], "path": "/substack/post", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "publication", "required": true, "type": "string"}, {"in": "query", "name": "slug", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "substack-publication": {"bodyParam": null, "bodyRequired": false, "id": "substack-publication", "method": "GET", "params": [{"description": "Publication subdomain or custom domain. Provide this or publication_id.", "in": "query", "name": "publication", "type": "string", "x-example": "semianalysis"}, {"description": "Numeric publication id. Cheaper than resolving by name. Provide this or publication.", "in": "query", "name": "publication_id", "type": "integer", "x-example": 6349492}], "path": "/substack/publication", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "publication", "type": "string"}, {"in": "query", "name": "publication_id", "type": "integer"}], "security": ["ApiKeyAuth"]}, "substack-publication-contributors": {"bodyParam": null, "bodyRequired": false, "id": "substack-publication-contributors", "method": "GET", "params": [{"description": "Publication subdomain or custom domain", "in": "query", "name": "publication", "required": true, "type": "string", "x-example": "www.thefp.com"}, {"default": 0, "description": "Zero-based page", "in": "query", "name": "page", "type": "integer"}], "path": "/substack/publication/contributors", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "publication", "required": true, "type": "string"}, {"in": "query", "name": "page", "type": "integer"}], "security": ["ApiKeyAuth"]}, "substack-publication-posts": {"bodyParam": null, "bodyRequired": false, "id": "substack-publication-posts", "method": "GET", "params": [{"description": "Publication subdomain or custom domain", "in": "query", "name": "publication", "required": true, "type": "string", "x-example": "semianalysis"}, {"description": "Full-text filter over the publication's own posts", "in": "query", "name": "search", "type": "string", "x-example": "nvidia"}, {"default": "new", "description": "Archive ordering", "enum": ["new", "top", "community"], "in": "query", "name": "sort", "type": "string"}, {"default": 0, "description": "Zero-based row offset. offset plus limit must not exceed 160 rows.", "in": "query", "name": "offset", "type": "integer"}, {"default": 12, "description": "Rows per page, 1-50. The requested offset-plus-limit window is capped at 160 rows.", "in": "query", "name": "limit", "type": "integer"}], "path": "/substack/publication/posts", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "publication", "required": true, "type": "string"}, {"in": "query", "name": "search", "type": "string"}, {"enum": ["new", "top", "community"], "in": "query", "name": "sort", "type": "string"}, {"in": "query", "name": "offset", "type": "integer"}, {"in": "query", "name": "limit", "type": "integer"}], "security": ["ApiKeyAuth"]}, "substack-publication-recommendations": {"bodyParam": null, "bodyRequired": false, "id": "substack-publication-recommendations", "method": "GET", "params": [{"description": "Numeric publication id", "in": "query", "name": "publication_id", "required": true, "type": "integer", "x-example": 6349492}], "path": "/substack/publication/recommendations", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "publication_id", "required": true, "type": "integer"}], "security": ["ApiKeyAuth"]}, "substack-search": {"bodyParam": null, "bodyRequired": false, "id": "substack-search", "method": "GET", "params": [{"description": "Search text", "in": "query", "name": "query", "required": true, "type": "string", "x-example": "artificial intelligence"}, {"default": 0, "description": "Zero-based page, 20 posts per page", "in": "query", "name": "page", "type": "integer"}, {"description": "Numeric publication id whose own matching posts are returned in focused_posts", "in": "query", "name": "focus_publication_id", "type": "integer", "x-example": 6349492}, {"description": "Cap on focused_posts, 1-20. Requires focus_publication_id.", "in": "query", "name": "focus_limit", "type": "integer"}], "path": "/substack/search", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "query", "required": true, "type": "string"}, {"in": "query", "name": "page", "type": "integer"}, {"in": "query", "name": "focus_publication_id", "type": "integer"}, {"in": "query", "name": "focus_limit", "type": "integer"}], "security": ["ApiKeyAuth"]}, "substack-user": {"bodyParam": null, "bodyRequired": false, "id": "substack-user", "method": "GET", "params": [{"description": "Substack profile handle", "in": "query", "name": "handle", "required": true, "type": "string", "x-example": "pragmaticengineer"}], "path": "/substack/user", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "handle", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "substack-user-activity": {"bodyParam": null, "bodyRequired": false, "id": "substack-user-activity", "method": "GET", "params": [{"description": "Numeric user id from the user endpoint", "in": "query", "name": "user_id", "required": true, "type": "integer", "x-example": 49731969}, {"description": "Comma-separated activity kinds: note, post, like, replies, restack", "in": "query", "name": "types", "type": "string", "x-example": "note,post"}, {"description": "Opaque cursor from a previous response's next_cursor", "in": "query", "name": "cursor", "type": "string"}], "path": "/substack/user/activity", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "user_id", "required": true, "type": "integer"}, {"in": "query", "name": "types", "type": "string"}, {"in": "query", "name": "cursor", "type": "string"}], "security": ["ApiKeyAuth"]}, "substack-user-connections": {"bodyParam": null, "bodyRequired": false, "id": "substack-user-connections", "method": "GET", "params": [{"description": "Numeric user id from /substack/user", "in": "query", "name": "user_id", "required": true, "type": "integer", "x-example": 49731969}, {"default": "followers", "description": "Which list to read", "enum": ["followers", "following", "subscribers"], "in": "query", "name": "list", "type": "string"}], "path": "/substack/user/connections", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "user_id", "required": true, "type": "integer"}, {"enum": ["followers", "following", "subscribers"], "in": "query", "name": "list", "type": "string"}], "security": ["ApiKeyAuth"]}, "substack-user-search": {"bodyParam": null, "bodyRequired": false, "id": "substack-user-search", "method": "GET", "params": [{"description": "Search text matched against profile names and handles", "in": "query", "name": "query", "required": true, "type": "string", "x-example": "pragmatic engineer"}, {"default": 0, "description": "Zero-based page", "in": "query", "name": "page", "type": "integer"}], "path": "/substack/user/search", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "query", "required": true, "type": "string"}, {"in": "query", "name": "page", "type": "integer"}], "security": ["ApiKeyAuth"]}}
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
            'User-Agent: crawlora-substack-php/0.1.0',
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

    public function categories(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("substack-categories", $params, $responseType);
    }
    public function category(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("substack-category", $params, $responseType);
    }
    public function explore(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("substack-explore", $params, $responseType);
    }
    public function leaderboard(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("substack-leaderboard", $params, $responseType);
    }
    public function note(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("substack-note", $params, $responseType);
    }
    public function note_replies(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("substack-note-replies", $params, $responseType);
    }
    public function note_restacks(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("substack-note-restacks", $params, $responseType);
    }
    public function notes(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("substack-notes", $params, $responseType);
    }
    public function notes_tabs(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("substack-notes-tabs", $params, $responseType);
    }
    public function post(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("substack-post", $params, $responseType);
    }
    public function publication(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("substack-publication", $params, $responseType);
    }
    public function publication_contributors(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("substack-publication-contributors", $params, $responseType);
    }
    public function publication_posts(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("substack-publication-posts", $params, $responseType);
    }
    public function publication_recommendations(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("substack-publication-recommendations", $params, $responseType);
    }
    public function search(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("substack-search", $params, $responseType);
    }
    public function user(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("substack-user", $params, $responseType);
    }
    public function user_activity(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("substack-user-activity", $params, $responseType);
    }
    public function user_connections(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("substack-user-connections", $params, $responseType);
    }
    public function user_search(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("substack-user-search", $params, $responseType);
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
