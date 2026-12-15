import { groups } from "./operations.js";
import {
  CrawloraClient,
  CrawloraClientError,
  CrawloraError,
  CrawloraNetworkError,
  CrawloraServerError
} from "./client.js";

export class SubstackClient extends CrawloraClient {
  constructor(options = {}) {
    super({ ...options, userAgent: options.userAgent ?? "crawlora-substack-js/0.1.0" });
    this["categories"] = (...args) => this.request("substack-categories", ...args);
    this["category"] = (...args) => this.request("substack-category", ...args);
    this["explore"] = (...args) => this.request("substack-explore", ...args);
    this["leaderboard"] = (...args) => this.request("substack-leaderboard", ...args);
    this["note"] = (...args) => this.request("substack-note", ...args);
    this["noteReplies"] = (...args) => this.request("substack-note-replies", ...args);
    this["noteRestacks"] = (...args) => this.request("substack-note-restacks", ...args);
    this["notes"] = (...args) => this.request("substack-notes", ...args);
    this["notesTabs"] = (...args) => this.request("substack-notes-tabs", ...args);
    this["post"] = (...args) => this.request("substack-post", ...args);
    this["publication"] = (...args) => this.request("substack-publication", ...args);
    this["publicationContributors"] = (...args) => this.request("substack-publication-contributors", ...args);
    this["publicationPosts"] = (...args) => this.request("substack-publication-posts", ...args);
    this["publicationRecommendations"] = (...args) => this.request("substack-publication-recommendations", ...args);
    this["search"] = (...args) => this.request("substack-search", ...args);
    this["user"] = (...args) => this.request("substack-user", ...args);
    this["userActivity"] = (...args) => this.request("substack-user-activity", ...args);
    this["userConnections"] = (...args) => this.request("substack-user-connections", ...args);
    this["userSearch"] = (...args) => this.request("substack-user-search", ...args);
  }
}

export { SubstackClient as Client };
export {
  CrawloraClient,
  CrawloraClientError,
  CrawloraError,
  CrawloraNetworkError,
  CrawloraServerError
};
export { groups, operations, operationCount, OperationIds } from "./operations.js";
export const VERSION = "0.1.0";
export default SubstackClient;
