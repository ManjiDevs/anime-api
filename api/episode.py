import json
import requests

API_KEY = "AIzaSyC_PFb2tQmesXicAtvD5r2tdt2mlHSba2Q"
PROJECT_ID = "manjitv-d7f92"
BASE_URL = f"https://firestore.googleapis.com/v1/projects/{PROJECT_ID}/databases/(default)/documents"

def handler(request):
    if request.method != "POST":
        return {"statusCode": 405, "body": "Method not allowed"}

    data = request.json
    anime_slug = data.get("anime_slug")
    tmdb_id = data.get("tmdb_id")
    season = str(data.get("season"))
    episode = str(data.get("episode"))
    hydrax_slug = data.get("hydrax_slug")

    # Save anime base info
    anime_path = f"{BASE_URL}/anime/{anime_slug}"
    if tmdb_id:
        requests.patch(anime_path, json={"fields": {"tmdb_id": {"integerValue": tmdb_id}}})

    # Save episode
    ep_path = f"{anime_path}/seasons/{season}/episodes/{episode}"
    doc = {"fields": {"hydrax_slug": {"stringValue": hydrax_slug}}}
    res = requests.patch(ep_path, json=doc)
    return {"statusCode": 200, "body": json.dumps(res.json())}