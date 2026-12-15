import os
import json
import time
import requests
from datetime import datetime, timezone, timedelta
from dotenv import load_dotenv

load_dotenv()
API_KEY = os.getenv("RIOT_API_KEY")
HEADERS = {"X-Riot-Token": API_KEY}
REGION = "europe"      # regional routing for Account-V1 / Match-V5
PLATFORM = "euw1"      # platform routing (used only if League-V4 is needed later, just in case)
RAW_DIR = os.path.join(os.path.dirname(__file__), "..", "data", "raw")
os.makedirs(RAW_DIR, exist_ok=True)

# Conservative delay to stay well under 100 req / 2 min
DELAY_SECONDS = 1.5


def get_puuid(game_name: str, tag_line: str) -> str:
    url = f"https://{REGION}.api.riotgames.com/riot/account/v1/accounts/by-riot-id/{game_name}/{tag_line}"
    r = requests.get(url, headers=HEADERS)
    r.raise_for_status()
    return r.json()["puuid"]


def get_match_ids(puuid: str, queue: int = 420, count: int = 100,
                  start_time: int | None = None, end_time: int | None = None):
    """Fetch match IDs for a PUUID. start_time/end_time are Unix seconds (UTC)."""
    url = f"https://{REGION}.api.riotgames.com/lol/match/v5/matches/by-puuid/{puuid}/ids"
    params = {"queue": queue, "count": count}
    if start_time is not None:
        params["startTime"] = int(start_time)
    if end_time is not None:
        params["endTime"] = int(end_time)
    r = requests.get(url, headers=HEADERS, params=params)
    r.raise_for_status()
    return r.json()


def fetch_and_save_match(match_id: str) -> bool:
    """Download one match JSON and save it. Returns True if newly saved."""
    out_path = os.path.join(RAW_DIR, f"{match_id}.json")
    if os.path.exists(out_path):
        return False  # already downloaded, skip
    url = f"https://{REGION}.api.riotgames.com/lol/match/v5/matches/{match_id}"
    r = requests.get(url, headers=HEADERS)
    if r.status_code == 429:
        print(f"Rate limited on {match_id}; sleeping 120s")
        time.sleep(120)
        return fetch_and_save_match(match_id)
    r.raise_for_status()
    with open(out_path, "w") as f:
        json.dump(r.json(), f)
    time.sleep(DELAY_SECONDS)
    return True

def unix_seconds(dt: datetime) -> int:
    return int(dt.replace(tzinfo=timezone.utc).timestamp())

if __name__ == "__main__":
    # Example: pull matches from the last year
    puuid = get_puuid("slash353", "EUW")
    now = datetime.now(timezone.utc)
    two_weeks_ago = now - timedelta(days=365)
    start = unix_seconds(two_weeks_ago)
    end = unix_seconds(now)

    ids = get_match_ids(puuid, queue=420, count=100, start_time=start, end_time=end)
    print(f"Found {len(ids)} match IDs")

    saved = 0
    for i, mid in enumerate(ids, 1):
        try:
            if fetch_and_save_match(mid):
                saved += 1
        except requests.HTTPError as e:
            print(f"HTTP error on {mid}: {e}")
        if i % 10 == 0:
            print(f"Progress: {i}/{len(ids)} (saved {saved})")

    print(f"Done. Saved {saved} new match files to {RAW_DIR}")

