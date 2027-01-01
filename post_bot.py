import os
import random
import sys
import time
import requests

GRAPH_VERSION = "v27.0"

FB_PAGE_ID = os.environ.get("FB_PAGE_ID")
FB_PAGE_TOKEN = os.environ.get("FB_PAGE_TOKEN")
IG_USER_ID = os.environ.get("IG_USER_ID")
UNSPLASH_ACCESS_KEY = os.environ.get("UNSPLASH_ACCESS_KEY")

TOPICS = [
    ("organic farming", "Healthy soil is the foundation of every thriving harvest. Compost naturally, mulch wisely, and let nature do the heavy lifting."),
    ("vegetable garden", "Growing your own food brings freshness, nutrition, and peace of mind straight to your table. Start small and stay consistent."),
    ("coconut farm", "From root to crown, sustainable orchard care keeps palms productive for decades. Proper irrigation and organic nutrients make all the difference."),
    ("agriculture field", "Smart farming balances tradition with modern care—protecting soil health, conserving water, and maximizing every season's yield."),
    ("greenhouse plants", "Consistent watering, good airflow, and morning sunlight are the three simple keys to vibrant, disease-free crops."),
    ("irrigation farming", "Every drop counts. Drip irrigation and early-morning watering reduce evaporation and deliver moisture straight to the root zone."),
]

HASHTAGS = "#SmartGrowDaily #AgriWorld #SustainableFarming #OrganicFarming #GardeningTips #FarmLife #Agriculture"


def fetch_unsplash_image(query: str) -> str:
    if not UNSPLASH_ACCESS_KEY:
        raise ValueError("Missing UNSPLASH_ACCESS_KEY environment variable.")

    url = "https://api.unsplash.com/photos/random"
    params = {
        "query": query,
        "orientation": "squarish",
        "client_id": UNSPLASH_ACCESS_KEY,
    }
    resp = requests.get(url, params=params, timeout=30)
    resp.raise_for_status()
    data = resp.json()
    return data["urls"]["regular"]


def post_to_facebook(image_url: str, caption: str) -> None:
    if not FB_PAGE_ID or not FB_PAGE_TOKEN:
        print("Skipping Facebook: FB_PAGE_ID or FB_PAGE_TOKEN not set.")
        return

    url = f"https://graph.facebook.com/{GRAPH_VERSION}/{FB_PAGE_ID}/photos"
    resp = requests.post(
        url,
        data={
            "url": image_url,
            "caption": caption,
            "access_token": FB_PAGE_TOKEN,
        },
        timeout=30,
    )
    data = resp.json()
    if "id" not in data:
        raise RuntimeError(f"Facebook post failed: {data}")

    print(f"Published to Facebook! Post ID: {data['id']}")


def post_to_instagram(image_url: str, caption: str) -> None:
    if not IG_USER_ID or not FB_PAGE_TOKEN:
        print("Skipping Instagram: IG_USER_ID or FB_PAGE_TOKEN not set.")
        return

    # Step 1: Create media container
    create_url = f"https://graph.facebook.com/{GRAPH_VERSION}/{IG_USER_ID}/media"
    create_resp = requests.post(
        create_url,
        data={
            "image_url": image_url,
            "caption": caption,
            "access_token": FB_PAGE_TOKEN,
        },
        timeout=30,
    )
    create_data = create_resp.json()
    if "id" not in create_data:
        raise RuntimeError(f"Instagram container creation failed: {create_data}")

    creation_id = create_data["id"]

    # Brief pause so Meta finishes fetching the image from Unsplash
    time.sleep(5)

    # Step 2: Publish media container
    publish_url = f"https://graph.facebook.com/{GRAPH_VERSION}/{IG_USER_ID}/media_publish"
    publish_resp = requests.post(
        publish_url,
        data={
            "creation_id": creation_id,
            "access_token": FB_PAGE_TOKEN,
        },
        timeout=30,
    )
    publish_data = publish_resp.json()
    if "id" not in publish_data:
        raise RuntimeError(f"Instagram publish failed: {publish_data}")

    print(f"Published to Instagram! Post ID: {publish_data['id']}")


def main() -> None:
    query, message = random.choice(TOPICS)
    caption = f"{message}\n\n{HASHTAGS}"

    print(f"Fetching Unsplash photo for topic: {query}")
    image_url = fetch_unsplash_image(query)
    print(f"Image URL: {image_url}")

    errors = []

    try:
        post_to_facebook(image_url, caption)
    except Exception as exc:
        print(f"Facebook error: {exc}", file=sys.stderr)
        errors.append(exc)

    try:
        post_to_instagram(image_url, caption)
    except Exception as exc:
        print(f"Instagram error: {exc}", file=sys.stderr)
        errors.append(exc)

    if errors:
        sys.exit(1)


if __name__ == "__main__":
    main()
