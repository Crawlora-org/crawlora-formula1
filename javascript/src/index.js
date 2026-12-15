import { groups } from "./operations.js";
import {
  CrawloraClient,
  CrawloraClientError,
  CrawloraError,
  CrawloraNetworkError,
  CrawloraServerError
} from "./client.js";

export class Formula1Client extends CrawloraClient {
  constructor(options = {}) {
    super({ ...options, userAgent: options.userAgent ?? "crawlora-formula1-js/0.1.0" });
    this["driver"] = (...args) => this.request("formula1-driver", ...args);
    this["driverGrid"] = (...args) => this.request("formula1-driver-grid", ...args);
    this["driverSeasonResults"] = (...args) => this.request("formula1-driver-season-results", ...args);
    this["driverStandings"] = (...args) => this.request("formula1-driver-standings", ...args);
    this["fantasyCircuits"] = (...args) => this.request("formula1-fantasy-circuits", ...args);
    this["fantasyPlayerStats"] = (...args) => this.request("formula1-fantasy-player-stats", ...args);
    this["fantasyPlayers"] = (...args) => this.request("formula1-fantasy-players", ...args);
    this["fantasyReference"] = (...args) => this.request("formula1-fantasy-reference", ...args);
    this["fantasySchedule"] = (...args) => this.request("formula1-fantasy-schedule", ...args);
    this["fantasyTranslations"] = (...args) => this.request("formula1-fantasy-translations", ...args);
    this["filters"] = (...args) => this.request("formula1-filters", ...args);
    this["jsonAwards"] = (...args) => this.request("formula1-json-awards", ...args);
    this["jsonConstructors"] = (...args) => this.request("formula1-json-constructors", ...args);
    this["jsonDriverAssembly"] = (...args) => this.request("formula1-json-driver-assembly", ...args);
    this["jsonDrivers"] = (...args) => this.request("formula1-json-drivers", ...args);
    this["jsonEditorial"] = (...args) => this.request("formula1-json-editorial", ...args);
    this["jsonEventTracker"] = (...args) => this.request("formula1-json-event-tracker", ...args);
    this["jsonMeetingDatasets"] = (...args) => this.request("formula1-json-meeting-datasets", ...args);
    this["jsonMeetings"] = (...args) => this.request("formula1-json-meetings", ...args);
    this["jsonRaceAssembly"] = (...args) => this.request("formula1-json-race-assembly", ...args);
    this["jsonResults"] = (...args) => this.request("formula1-json-results", ...args);
    this["jsonSeasonAward"] = (...args) => this.request("formula1-json-season-award", ...args);
    this["jsonTeamAssembly"] = (...args) => this.request("formula1-json-team-assembly", ...args);
    this["meetings"] = (...args) => this.request("formula1-meetings", ...args);
    this["raceCalendar"] = (...args) => this.request("formula1-race-calendar", ...args);
    this["raceHub"] = (...args) => this.request("formula1-race-hub", ...args);
    this["seasonAwards"] = (...args) => this.request("formula1-season-awards", ...args);
    this["seasonResults"] = (...args) => this.request("formula1-season-results", ...args);
    this["seasons"] = (...args) => this.request("formula1-seasons", ...args);
    this["sessionResults"] = (...args) => this.request("formula1-session-results", ...args);
    this["team"] = (...args) => this.request("formula1-team", ...args);
    this["teamGrid"] = (...args) => this.request("formula1-team-grid", ...args);
    this["teamSeasonResults"] = (...args) => this.request("formula1-team-season-results", ...args);
    this["teamStandings"] = (...args) => this.request("formula1-team-standings", ...args);
  }
}

export { Formula1Client as Client };
export {
  CrawloraClient,
  CrawloraClientError,
  CrawloraError,
  CrawloraNetworkError,
  CrawloraServerError
};
export { groups, operations, operationCount, OperationIds } from "./operations.js";
export const VERSION = "0.1.0";
export default Formula1Client;
