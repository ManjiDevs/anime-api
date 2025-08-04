import requests
import json

API_KEY = "AIzaSyC_PFb2tQmesXicAtvD5r2tdt2mlHSba2Q"
PROJECT_ID = "manjitv-d7f92"
BASE_URL = f"https://firestore.googleapis.com/v1/projects/{PROJECT_ID}/databases/(default)/documents"

def handler(request, anime_slug=None, season=None, episode=None):
    path = f"{BASE_URL}/anime/{anime_slug}/seasons/{season}/episodes/{episode}"
    res = requests.delete(path)
    return {"statusCode": 200, "body": json.dumps({"status": res.status_code == 200})}