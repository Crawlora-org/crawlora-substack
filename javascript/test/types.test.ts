import { SubstackClient } from "../src/index.js";

const client = new SubstackClient({ apiKey: "test-key" });
void client.category({"category_id": "sample"});
void client.request("substack-category", {"category_id": "sample"});
const streamResponse: Promise<Response> = client.request("substack-category", {"category_id": "sample"}, { responseType: "stream" });
const operationStream: Promise<Response> = client.operation("substack-category", {"category_id": "sample"}, { responseType: "stream" });
const directStream: Promise<Response> = client.category({"category_id": "sample"}, { responseType: "stream" });
void streamResponse; void operationStream; void directStream;
void client.request("substack-category", {"category_id": "sample", "type": "paid", "page": 1}, { responseType: "text" });
const rawText: Promise<string> = client.request("substack-category", {"category_id": "sample"}, { responseType: "text" });
void rawText;


void client.categories();
void client.request("substack-categories");
// @ts-expect-error The selected operation requires its documented params.
void client.category();
