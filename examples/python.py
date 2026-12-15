import os

from crawlora_formula1 import Formula1Client

api_key = os.environ.get("CRAWLORA_API_KEY")
if not api_key:
    raise RuntimeError("Set CRAWLORA_API_KEY before running this example.")

with Formula1Client(api_key=api_key) as client:
    race_calendar = client.race_calendar(season=2025)
    print('race_calendar', race_calendar)
    driver_standings = client.driver_standings(season=2025)
    print('driver_standings', driver_standings)
