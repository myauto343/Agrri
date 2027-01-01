import json
import os
import random
import sys
from pathlib import Path
import requests

FB_PAGE_ID = os.environ["FB_PAGE_ID"]
FB_PAGE_TOKEN = os.environ["FB_PAGE_TOKEN"]
UNSPLASH_ACCESS_KEY = os.environ["UNSPLASH_ACCESS_KEY"]

POSTED_FILE = Path("posted.json")
MAX_HISTORY = 1000

TOPICS = [
    {
        "query": "organic vegetable garden soil",
        "tip_en": "Healthy soil = healthy harvest. Add compost and mulch to lock in moisture and feed roots naturally.",
        "tip_ta": "வளமான மண் இருந்தால் நல்ல அறுவடை! இயற்கை உரம் மற்றும் மூடாக்கு (mulch) போட்டு மண்ணின் ஈரப்பதத்தைக் காத்திடுங்கள்.",
        "hashtags": "#SoilCare #OrganicGardening #SmartFarming #AgriWorld #விவசாயம்",
    },
    {
        "query": "coconut farm trees",
        "tip_en": "Basin irrigation around coconut trees saves water and directs nutrients straight to the active root zone.",
        "tip_ta": "தென்னை மரங்களுக்கு வட்டப் பாத்தி அமைத்து நீர் பாய்ச்சுவது நீரைச் சேமித்து வேர்களுக்கு நேரடியாக சத்து சேர்க்கும்.",
        "hashtags": "#CoconutFarming #IrrigationTips #FarmingTips #AgriWorld #தென்னைவிவசாயம்",
    },
    {
        "query": "drip irrigation agriculture farm",
        "tip_en": "Switch to drip irrigation to cut water waste by up to 50% and keep leaves dry to prevent fungal disease.",
        "tip_ta": "சொட்டு நீர்ப் பாசனம் மூலம் தண்ணீரைச் சேமிக்கலாம், இலைகள் நனையாமல் இருப்பதால் பூஞ்சை நோய்களையும் தவிர்க்கலாம்.",
        "hashtags": "#DripIrrigation #WaterSaving #ModernFarming #AgriWorld #சொட்டுநீர்ப்பாசனம்",
    },
    {
        "query": "home garden seedlings sprout",
        "tip_en": "Start seeds in well-draining cocopeat mix and water gently in the morning for stronger roots.",
        "tip_ta": "காய்கறி விதைகளை கோகோபீட் (cocopeat) கலவையில் விதைத்து, காலை நேரத்தில் மென்மையாக நீர் தெளித்தால் வலுவான நாற்றுகள் கிடைக்கும்.",
        "hashtags": "#SeedStarting #HomeGardening #GrowYourOwn #AgriWorld #மாடித்தோட்டம்",
    },
    {
        "query": "rice paddy harvest field",
        "tip_en": "Morning or evening watering reduces evaporation and keeps plants hydrated during hot days.",
        "tip_ta": "காலை அல்லது மாலை நேரத்தில் நீர் பாய்ச்சுவது நீர் ஆவியாவதைக் குறைத்து செடிகளை வெயிலில் இருந்து காக்கும்.",
        "hashtags": "#Agriculture #FarmLife #CropCare #AgriWorld #இயற்கைவிவசாயம்",
    },
]


def load_posted():
    if POSTED_FILE.exists():
        try:
            return json.loads(POSTED_FILE.read_text(encoding="utf-8"))
        except json.JSONDecodeError:
            return []
    return []


def save_posted(posted):
    POSTED_FILE.write_text(
        json.dumps(posted[-MAX_HISTORY:], indent=2),
        encoding="utf-8",
    )


def fetch_unsplash_photo(query, posted_ids):
    resp = requests.get(
        "https://api.unsplash.com/search/photos",
        params={
            "query": query,
            "per_page": 20,
            "orientation": "landscape",
            "content_filter": "high",
        },
        headers={"Authorization": f"Client-ID {UNSPLASH_ACCESS_KEY}"},
        timeout=30,
    )
    resp.raise_for_status()
    results = resp.json().get("results", [])
    fresh = [p for p in results if p["id"] not in posted_ids]
    if not fresh:
        return None
    return random.choice(fresh)


def post_photo_to_fb(image_url, caption):
    resp = requests.post(
        f"https://graph.facebook.com/v27.0/{FB_PAGE_ID}/photos",
        data={
            "url": image_url,
            "caption": caption,
            "access_token": FB_PAGE_TOKEN,
        },
        timeout=45,
    )
    resp.raise_for_status()
    return resp.json()


def main():
    posted = load_posted()
    posted_set = set(posted)

    topic = random.choice(TOPICS)
    photo = fetch_unsplash_photo(topic["query"], posted_set)
    if not photo:
        print("No fresh photo found for this run. Exiting cleanly.")
        sys.exit(0)

    photographer = photo.get("user", {}).get("name", "Unsplash")
    caption = (
        f"{topic['tip_en']}\n\n"
        f"{topic['tip_ta']}\n\n"
        f"Photo: {photographer} (Unsplash)\n"
        f"{topic['hashtags']}"
    )

    result = post_photo_to_fb(photo["urls"]["regular"], caption)
    print("Posted successfully:", result)

    posted.append(photo["id"])
    save_posted(posted)


if __name__ == "__main__":
    main()
