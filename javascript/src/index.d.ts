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

export class Formula1Client extends CrawloraClient {
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  driver(params: OperationParamsMap["formula1-driver"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  driverGrid(params?: OperationParamsMap["formula1-driver-grid"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  driverSeasonResults(params: OperationParamsMap["formula1-driver-season-results"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  driverStandings(params?: OperationParamsMap["formula1-driver-standings"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  fantasyCircuits(params?: OperationParamsMap["formula1-fantasy-circuits"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  fantasyPlayerStats(params: OperationParamsMap["formula1-fantasy-player-stats"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  fantasyPlayers(params: OperationParamsMap["formula1-fantasy-players"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  fantasyReference(params: OperationParamsMap["formula1-fantasy-reference"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  fantasySchedule(params?: OperationParamsMap["formula1-fantasy-schedule"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  fantasyTranslations(params?: OperationParamsMap["formula1-fantasy-translations"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  filters(params?: OperationParamsMap["formula1-filters"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  jsonAwards(params: OperationParamsMap["formula1-json-awards"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  jsonConstructors(params: OperationParamsMap["formula1-json-constructors"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  jsonDriverAssembly(params?: OperationParamsMap["formula1-json-driver-assembly"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  jsonDrivers(params: OperationParamsMap["formula1-json-drivers"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  jsonEditorial(params: OperationParamsMap["formula1-json-editorial"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  jsonEventTracker(params?: OperationParamsMap["formula1-json-event-tracker"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  jsonMeetingDatasets(params: OperationParamsMap["formula1-json-meeting-datasets"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  jsonMeetings(params: OperationParamsMap["formula1-json-meetings"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  jsonRaceAssembly(params?: OperationParamsMap["formula1-json-race-assembly"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  jsonResults(params: OperationParamsMap["formula1-json-results"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  jsonSeasonAward(params: OperationParamsMap["formula1-json-season-award"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  jsonTeamAssembly(params?: OperationParamsMap["formula1-json-team-assembly"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  meetings(params?: OperationParamsMap["formula1-meetings"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  raceCalendar(params?: OperationParamsMap["formula1-race-calendar"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  raceHub(params: OperationParamsMap["formula1-race-hub"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  seasonAwards(params: OperationParamsMap["formula1-season-awards"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  seasonResults(params?: OperationParamsMap["formula1-season-results"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  seasons(params?: OperationParamsMap["formula1-seasons"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  sessionResults(params: OperationParamsMap["formula1-session-results"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  team(params: OperationParamsMap["formula1-team"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  teamGrid(params?: OperationParamsMap["formula1-team-grid"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  teamSeasonResults(params: OperationParamsMap["formula1-team-season-results"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  teamStandings(params?: OperationParamsMap["formula1-team-standings"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  driver(params: OperationParamsMap["formula1-driver"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  driverGrid(params?: OperationParamsMap["formula1-driver-grid"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  driverSeasonResults(params: OperationParamsMap["formula1-driver-season-results"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  driverStandings(params?: OperationParamsMap["formula1-driver-standings"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  fantasyCircuits(params?: OperationParamsMap["formula1-fantasy-circuits"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  fantasyPlayerStats(params: OperationParamsMap["formula1-fantasy-player-stats"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  fantasyPlayers(params: OperationParamsMap["formula1-fantasy-players"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  fantasyReference(params: OperationParamsMap["formula1-fantasy-reference"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  fantasySchedule(params?: OperationParamsMap["formula1-fantasy-schedule"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  fantasyTranslations(params?: OperationParamsMap["formula1-fantasy-translations"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  filters(params?: OperationParamsMap["formula1-filters"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  jsonAwards(params: OperationParamsMap["formula1-json-awards"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  jsonConstructors(params: OperationParamsMap["formula1-json-constructors"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  jsonDriverAssembly(params?: OperationParamsMap["formula1-json-driver-assembly"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  jsonDrivers(params: OperationParamsMap["formula1-json-drivers"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  jsonEditorial(params: OperationParamsMap["formula1-json-editorial"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  jsonEventTracker(params?: OperationParamsMap["formula1-json-event-tracker"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  jsonMeetingDatasets(params: OperationParamsMap["formula1-json-meeting-datasets"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  jsonMeetings(params: OperationParamsMap["formula1-json-meetings"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  jsonRaceAssembly(params?: OperationParamsMap["formula1-json-race-assembly"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  jsonResults(params: OperationParamsMap["formula1-json-results"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  jsonSeasonAward(params: OperationParamsMap["formula1-json-season-award"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  jsonTeamAssembly(params?: OperationParamsMap["formula1-json-team-assembly"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  meetings(params?: OperationParamsMap["formula1-meetings"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  raceCalendar(params?: OperationParamsMap["formula1-race-calendar"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  raceHub(params: OperationParamsMap["formula1-race-hub"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  seasonAwards(params: OperationParamsMap["formula1-season-awards"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  seasonResults(params?: OperationParamsMap["formula1-season-results"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  seasons(params?: OperationParamsMap["formula1-seasons"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  sessionResults(params: OperationParamsMap["formula1-session-results"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  team(params: OperationParamsMap["formula1-team"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  teamGrid(params?: OperationParamsMap["formula1-team-grid"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  teamSeasonResults(params: OperationParamsMap["formula1-team-season-results"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  teamStandings(params?: OperationParamsMap["formula1-team-standings"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;

  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  request<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  operation<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  driver(...args: OperationRequestArgs<"formula1-driver">): Promise<OperationResponseMap["formula1-driver"]>;
  driverGrid(...args: OperationRequestArgs<"formula1-driver-grid">): Promise<OperationResponseMap["formula1-driver-grid"]>;
  driverSeasonResults(...args: OperationRequestArgs<"formula1-driver-season-results">): Promise<OperationResponseMap["formula1-driver-season-results"]>;
  driverStandings(...args: OperationRequestArgs<"formula1-driver-standings">): Promise<OperationResponseMap["formula1-driver-standings"]>;
  fantasyCircuits(...args: OperationRequestArgs<"formula1-fantasy-circuits">): Promise<OperationResponseMap["formula1-fantasy-circuits"]>;
  fantasyPlayerStats(...args: OperationRequestArgs<"formula1-fantasy-player-stats">): Promise<OperationResponseMap["formula1-fantasy-player-stats"]>;
  fantasyPlayers(...args: OperationRequestArgs<"formula1-fantasy-players">): Promise<OperationResponseMap["formula1-fantasy-players"]>;
  fantasyReference(...args: OperationRequestArgs<"formula1-fantasy-reference">): Promise<OperationResponseMap["formula1-fantasy-reference"]>;
  fantasySchedule(...args: OperationRequestArgs<"formula1-fantasy-schedule">): Promise<OperationResponseMap["formula1-fantasy-schedule"]>;
  fantasyTranslations(...args: OperationRequestArgs<"formula1-fantasy-translations">): Promise<OperationResponseMap["formula1-fantasy-translations"]>;
  filters(...args: OperationRequestArgs<"formula1-filters">): Promise<OperationResponseMap["formula1-filters"]>;
  jsonAwards(...args: OperationRequestArgs<"formula1-json-awards">): Promise<OperationResponseMap["formula1-json-awards"]>;
  jsonConstructors(...args: OperationRequestArgs<"formula1-json-constructors">): Promise<OperationResponseMap["formula1-json-constructors"]>;
  jsonDriverAssembly(...args: OperationRequestArgs<"formula1-json-driver-assembly">): Promise<OperationResponseMap["formula1-json-driver-assembly"]>;
  jsonDrivers(...args: OperationRequestArgs<"formula1-json-drivers">): Promise<OperationResponseMap["formula1-json-drivers"]>;
  jsonEditorial(...args: OperationRequestArgs<"formula1-json-editorial">): Promise<OperationResponseMap["formula1-json-editorial"]>;
  jsonEventTracker(...args: OperationRequestArgs<"formula1-json-event-tracker">): Promise<OperationResponseMap["formula1-json-event-tracker"]>;
  jsonMeetingDatasets(...args: OperationRequestArgs<"formula1-json-meeting-datasets">): Promise<OperationResponseMap["formula1-json-meeting-datasets"]>;
  jsonMeetings(...args: OperationRequestArgs<"formula1-json-meetings">): Promise<OperationResponseMap["formula1-json-meetings"]>;
  jsonRaceAssembly(...args: OperationRequestArgs<"formula1-json-race-assembly">): Promise<OperationResponseMap["formula1-json-race-assembly"]>;
  jsonResults(...args: OperationRequestArgs<"formula1-json-results">): Promise<OperationResponseMap["formula1-json-results"]>;
  jsonSeasonAward(...args: OperationRequestArgs<"formula1-json-season-award">): Promise<OperationResponseMap["formula1-json-season-award"]>;
  jsonTeamAssembly(...args: OperationRequestArgs<"formula1-json-team-assembly">): Promise<OperationResponseMap["formula1-json-team-assembly"]>;
  meetings(...args: OperationRequestArgs<"formula1-meetings">): Promise<OperationResponseMap["formula1-meetings"]>;
  raceCalendar(...args: OperationRequestArgs<"formula1-race-calendar">): Promise<OperationResponseMap["formula1-race-calendar"]>;
  raceHub(...args: OperationRequestArgs<"formula1-race-hub">): Promise<OperationResponseMap["formula1-race-hub"]>;
  seasonAwards(...args: OperationRequestArgs<"formula1-season-awards">): Promise<OperationResponseMap["formula1-season-awards"]>;
  seasonResults(...args: OperationRequestArgs<"formula1-season-results">): Promise<OperationResponseMap["formula1-season-results"]>;
  seasons(...args: OperationRequestArgs<"formula1-seasons">): Promise<OperationResponseMap["formula1-seasons"]>;
  sessionResults(...args: OperationRequestArgs<"formula1-session-results">): Promise<OperationResponseMap["formula1-session-results"]>;
  team(...args: OperationRequestArgs<"formula1-team">): Promise<OperationResponseMap["formula1-team"]>;
  teamGrid(...args: OperationRequestArgs<"formula1-team-grid">): Promise<OperationResponseMap["formula1-team-grid"]>;
  teamSeasonResults(...args: OperationRequestArgs<"formula1-team-season-results">): Promise<OperationResponseMap["formula1-team-season-results"]>;
  teamStandings(...args: OperationRequestArgs<"formula1-team-standings">): Promise<OperationResponseMap["formula1-team-standings"]>;
}
export { Formula1Client as Client };
export const operations: Record<string, OperationDefinition>;
export const groups: Record<string, Record<string, string>>;
export const operationCount: number;
export const OperationIds: Readonly<Record<string, OperationId>>;
export const VERSION: string;
export * from "./types.js";
export default Formula1Client;
