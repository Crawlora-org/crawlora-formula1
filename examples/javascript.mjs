import { Formula1Client } from "../javascript/src/index.js";

const apiKey = process.env.CRAWLORA_API_KEY;
if (!apiKey) throw new Error("Set CRAWLORA_API_KEY before running this example.");
const client = new Formula1Client({ apiKey });

  const raceCalendar = await client.raceCalendar({ season: 2025 });
  console.log("raceCalendar", raceCalendar);
  const driverStandings = await client.driverStandings({ season: 2025 });
  console.log("driverStandings", driverStandings);
