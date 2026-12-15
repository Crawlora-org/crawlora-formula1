import { Formula1Client } from "../src/index.js";

const client = new Formula1Client({ apiKey: "test-key" });
void client.driver({"driver_slug": "sample"});
void client.request("formula1-driver", {"driver_slug": "sample"});
const streamResponse: Promise<Response> = client.request("formula1-driver", {"driver_slug": "sample"}, { responseType: "stream" });
const operationStream: Promise<Response> = client.operation("formula1-driver", {"driver_slug": "sample"}, { responseType: "stream" });
const directStream: Promise<Response> = client.driver({"driver_slug": "sample"}, { responseType: "stream" });
void streamResponse; void operationStream; void directStream;
void client.request("formula1-driver", {"driver_slug": "sample"}, { responseType: "text" });
const rawText: Promise<string> = client.request("formula1-driver", {"driver_slug": "sample"}, { responseType: "text" });
void rawText;


void client.driverGrid();
void client.request("formula1-driver-grid");
// @ts-expect-error The selected operation requires its documented params.
void client.driver();
