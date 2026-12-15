import type {
  CrawloraGeneratedGroups,
  OperationId,
  OperationParamsMap,
  OperationRequestArgs,
  OperationResponseMap
} from "./types.js";

export type CrawloraParams = Record<string, unknown>;
export type CrawloraLogEvent = { event: string; [key: string]: unknown };
export interface CrawloraRequestContext { operationId: string; method: string; url: string; headers: Record<string, string> }
export type CrawloraBeforeRequest = (ctx: CrawloraRequestContext) => void | Promise<void>;
export type CrawloraAfterResponse = (operationId: string, status: number, headers: Record<string, string>, body: unknown) => unknown;

export interface CrawloraClientOptions {
  apiKey?: string;
  jwtToken?: string;
  baseUrl?: string;
  timeout?: number;
  retries?: number;
  retryDelay?: number;
  maxRetryDelay?: number;
  retryStatuses?: Iterable<number>;
  isRetryable?: (status: number, error: CrawloraError) => boolean;
  onRetry?: (attempt: number, error: CrawloraError, delay: number) => void;
  requestId?: boolean;
  idempotencyKeys?: boolean;
  rateLimit?: number;
  maxConcurrency?: number;
  logger?: (event: CrawloraLogEvent) => void;
  beforeRequest?: CrawloraBeforeRequest | Iterable<CrawloraBeforeRequest>;
  afterResponse?: CrawloraAfterResponse | Iterable<CrawloraAfterResponse>;
  headers?: Record<string, string>;
  userAgent?: string | false;
  fetch?: typeof globalThis.fetch;
}

export interface CrawloraRequestOptions {
  headers?: Record<string, string>;
  responseType?: "auto" | "json" | "text" | "stream";
  timeout?: number;
  signal?: AbortSignal;
  retries?: number;
  isRetryable?: (status: number, error: CrawloraError) => boolean;
}

export interface OperationDefinition {
  id: string; method: string; path: string; pathParams: string[];
  queryParams: Array<{ name: string; in?: "query"; collectionFormat?: string; type?: string; required?: boolean; enum?: string[] }>;
  formParams: Array<{ name: string; in?: "formData"; type?: string; required?: boolean; enum?: string[] }>;
  bodyParam?: string; bodyRequired?: boolean; consumes: string[]; produces: string[]; security: string[];
  paginatable?: boolean; cursorParams?: string[];
}

export class CrawloraError extends Error {
  status: number; code?: number; body: unknown; headers: Record<string, string>;
  response?: Response; cause?: unknown; retryable?: boolean; requestId?: string;
}
export class CrawloraClientError extends CrawloraError {}
export class CrawloraServerError extends CrawloraError {}
export class CrawloraNetworkError extends CrawloraError {}

export interface CrawloraPaginateOptions extends CrawloraRequestOptions {
  pageParam?: string; cursorParam?: string; nextCursor?: (page: unknown) => unknown;
  start?: unknown; step?: number; maxPages?: number;
}
export interface CrawloraPaginateItemsOptions extends CrawloraPaginateOptions {
  items?: (page: unknown) => Iterable<unknown>;
}

export class CrawloraClient {
  constructor(options?: CrawloraClientOptions);
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  request<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  operation<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  paginate<I extends OperationId>(operationId: I, params?: OperationParamsMap[I], options?: CrawloraPaginateOptions): AsyncGenerator<OperationResponseMap[I], void, unknown>;
  paginateItems<I extends OperationId>(operationId: I, params?: OperationParamsMap[I], options?: CrawloraPaginateItemsOptions): AsyncGenerator<unknown, void, unknown>;
  [group: string]: unknown;
}
export interface CrawloraClient extends CrawloraGeneratedGroups {}

export class SubstackClient extends CrawloraClient {
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  categories(params?: OperationParamsMap["substack-categories"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  category(params: OperationParamsMap["substack-category"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  explore(params?: OperationParamsMap["substack-explore"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  leaderboard(params: OperationParamsMap["substack-leaderboard"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  note(params: OperationParamsMap["substack-note"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  noteReplies(params: OperationParamsMap["substack-note-replies"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  noteRestacks(params: OperationParamsMap["substack-note-restacks"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  notes(params?: OperationParamsMap["substack-notes"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  notesTabs(params?: OperationParamsMap["substack-notes-tabs"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  post(params: OperationParamsMap["substack-post"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  publication(params?: OperationParamsMap["substack-publication"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  publicationContributors(params: OperationParamsMap["substack-publication-contributors"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  publicationPosts(params: OperationParamsMap["substack-publication-posts"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  publicationRecommendations(params: OperationParamsMap["substack-publication-recommendations"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  search(params: OperationParamsMap["substack-search"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  user(params: OperationParamsMap["substack-user"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  userActivity(params: OperationParamsMap["substack-user-activity"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  userConnections(params: OperationParamsMap["substack-user-connections"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  userSearch(params: OperationParamsMap["substack-user-search"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  categories(params?: OperationParamsMap["substack-categories"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  category(params: OperationParamsMap["substack-category"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  explore(params?: OperationParamsMap["substack-explore"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  leaderboard(params: OperationParamsMap["substack-leaderboard"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  note(params: OperationParamsMap["substack-note"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  noteReplies(params: OperationParamsMap["substack-note-replies"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  noteRestacks(params: OperationParamsMap["substack-note-restacks"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  notes(params?: OperationParamsMap["substack-notes"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  notesTabs(params?: OperationParamsMap["substack-notes-tabs"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  post(params: OperationParamsMap["substack-post"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  publication(params?: OperationParamsMap["substack-publication"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  publicationContributors(params: OperationParamsMap["substack-publication-contributors"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  publicationPosts(params: OperationParamsMap["substack-publication-posts"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  publicationRecommendations(params: OperationParamsMap["substack-publication-recommendations"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  search(params: OperationParamsMap["substack-search"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  user(params: OperationParamsMap["substack-user"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  userActivity(params: OperationParamsMap["substack-user-activity"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  userConnections(params: OperationParamsMap["substack-user-connections"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  userSearch(params: OperationParamsMap["substack-user-search"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;

  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  request<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  operation<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  categories(...args: OperationRequestArgs<"substack-categories">): Promise<OperationResponseMap["substack-categories"]>;
  category(...args: OperationRequestArgs<"substack-category">): Promise<OperationResponseMap["substack-category"]>;
  explore(...args: OperationRequestArgs<"substack-explore">): Promise<OperationResponseMap["substack-explore"]>;
  leaderboard(...args: OperationRequestArgs<"substack-leaderboard">): Promise<OperationResponseMap["substack-leaderboard"]>;
  note(...args: OperationRequestArgs<"substack-note">): Promise<OperationResponseMap["substack-note"]>;
  noteReplies(...args: OperationRequestArgs<"substack-note-replies">): Promise<OperationResponseMap["substack-note-replies"]>;
  noteRestacks(...args: OperationRequestArgs<"substack-note-restacks">): Promise<OperationResponseMap["substack-note-restacks"]>;
  notes(...args: OperationRequestArgs<"substack-notes">): Promise<OperationResponseMap["substack-notes"]>;
  notesTabs(...args: OperationRequestArgs<"substack-notes-tabs">): Promise<OperationResponseMap["substack-notes-tabs"]>;
  post(...args: OperationRequestArgs<"substack-post">): Promise<OperationResponseMap["substack-post"]>;
  publication(...args: OperationRequestArgs<"substack-publication">): Promise<OperationResponseMap["substack-publication"]>;
  publicationContributors(...args: OperationRequestArgs<"substack-publication-contributors">): Promise<OperationResponseMap["substack-publication-contributors"]>;
  publicationPosts(...args: OperationRequestArgs<"substack-publication-posts">): Promise<OperationResponseMap["substack-publication-posts"]>;
  publicationRecommendations(...args: OperationRequestArgs<"substack-publication-recommendations">): Promise<OperationResponseMap["substack-publication-recommendations"]>;
  search(...args: OperationRequestArgs<"substack-search">): Promise<OperationResponseMap["substack-search"]>;
  user(...args: OperationRequestArgs<"substack-user">): Promise<OperationResponseMap["substack-user"]>;
  userActivity(...args: OperationRequestArgs<"substack-user-activity">): Promise<OperationResponseMap["substack-user-activity"]>;
  userConnections(...args: OperationRequestArgs<"substack-user-connections">): Promise<OperationResponseMap["substack-user-connections"]>;
  userSearch(...args: OperationRequestArgs<"substack-user-search">): Promise<OperationResponseMap["substack-user-search"]>;
}
export { SubstackClient as Client };
export const operations: Record<string, OperationDefinition>;
export const groups: Record<string, Record<string, string>>;
export const operationCount: number;
export const OperationIds: Readonly<Record<string, OperationId>>;
export const VERSION: string;
export * from "./types.js";
export default SubstackClient;
