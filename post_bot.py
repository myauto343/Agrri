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
    (
        "organic farming",
        "நல்ல மண் வளமே செழிப்பான அறுவடையின் அடித்தளம். இயற்கை உரங்களைப் பயன்படுத்துங்கள், இயற்கையோடு இணைந்து விவசாயம் செய்யுங்கள்.\n\nHealthy soil is the foundation of every thriving harvest. Compost naturally, mulch wisely, and let nature do the heavy lifting."
    ),
    (
        "vegetable garden",
        "உங்கள் வீட்டிலேயே காய்கறி தோட்டம் அமைப்பது ஆரோக்கியமான உணவையும் மன அமைதியையும் தரும். சிறியதாகத் தொடங்கி தொடர்ந்து பராமரியுங்கள்.\n\nGrowing your own food brings freshness, nutrition, and peace of mind straight to your table. Start small and stay consistent."
    ),
    (
        "coconut farm",
        "வேர் முதல் குருத்து வரை முறையான பராமரிப்பு இருந்தால் தென்னை மரங்கள் பல தசாப்தங்கள் நல்ல மகசூல் தரும். சொட்டு நீர் பாசனமும் இயற்கை உரமும் மிக முக்கியம்.\n\nFrom root to crown, sustainable orchard care keeps palms productive for decades. Proper irrigation and organic nutrients make all the difference."
    ),
    (
        "agriculture field",
        "பாரம்பரிய விவசாய அறிவுடன் நவீன தொழில்நுட்பத்தை இணைத்தால் மண் வளமும் பாதுகாக்கப்படும், மகசூலும் பெருகும்.\n\nSmart farming balances tradition with modern care—protecting soil health, conserving water, and maximizing every season's yield."
    ),
    (
        "greenhouse plants",
        "சீரான தண்ணீர், நல்ல காற்றோட்டம், காலை வெயில்—இவை மூன்றும் நோய் இல்லாத ஆரோக்கியமான பயிர்களுக்கான எளிய ரகசியம்.\n\nConsistent watering, good airflow, and morning sunlight are the three simple keys to vibrant, disease-free crops."
    ),
    (
        "irrigation farming",
        "ஒவ்வொரு துளி நீரும் விலைமதிப்பற்றது. சொட்டு நீர் பாசனம் மூலம் நீரைச் சேமித்து நேரடியாக வேர்களுக்குச் செலுத்தலாம்.\n\nEvery drop counts. Drip irrigation and early-morning watering reduce evaporation and deliver moisture straight to the root zone."
    ),
    (
        "compost soil",
        "வீட்டுக் கழிவுகளையும் இலை தழைகளையும் இயற்கை உரமாக மாற்றுங்கள். அதுவே செடிகளுக்கு சிறந்த ஊட்டச்சத்து.\n\nTurn kitchen scraps and dry leaves into rich black gold. Homemade compost builds stronger roots and retains soil moisture."
    ),
    (
        "seedling plants",
        "ஆரோக்கியமான நாற்றுகளே சிறந்த பயிரின் முதல் படி. நல்ல விதைத் தேர்வில் எப்போதும் கவனம் செலுத்துங்கள்.\n\nStrong seedlings make strong crops. Always start with quality seeds, clean soil, and gentle morning sunlight."
    ),
    (
        "banana plantation",
        "வாழை மரங்களுக்கு போதுமான ஈரப்பதமும், காய்ந்த இலைகளை அகற்றும் பராமரிப்பும் இருந்தால் நல்ல குலைகள் கிடைக்கும்.\n\nHealthy banana plants thrive with steady moisture, mulched roots, and timely removal of dry leaves."
    ),
    (
        "rice paddy field",
        "வயல்வெளிகளின் பசுமை ஒரு நாட்டின் செழிப்பைக் காட்டும். நீர் மேலாண்மை நெல் சாகுபடியில் முக்கிய பங்கு வகிக்கிறது.\n\nGreen paddy fields reflect the strength of agriculture. Smart water management boosts yield while conserving resources."
    ),
    (
        "tomato garden",
        "தக்காளி செடிகளுக்கு நல்ல வெயிலும், முறையான தாங்கு குச்சியும், அடிப்பகுதி காற்றோட்டமும் கொடுத்தால் அதிக காய்கள் காய்க்கும்.\n\nTomatoes love full sun, sturdy support stakes, and good airflow around the lower leaves to prevent disease."
    ),
    (
        "herb garden",
        "துளசி, புதினா, கொத்தமல்லி போன்ற மூலிகைச் செடிகளை வீட்டுத் தோட்டத்தில் வளர்ப்பது எளிது; ஆரோக்கியத்திற்கும் சிறந்தது.\n\nGrowing herbs like mint, basil, and coriander at home is simple, fragrant, and brings fresh flavor to every meal."
    ),
    (
        "mulching garden",
        "மண்ணை காய்ந்த இலைகளால் மூடி (Mulching) வைத்தால் வெயில் காலத்தில் ஈரப்பதம் ஆவியாகாமல் தடுக்கலாம், களைகளும் குறையும்.\n\nMulching protects soil from harsh heat, locks in moisture, suppresses weeds, and slowly feeds the earth as it breaks down."
    ),
    (
        "rooftop garden",
        "மாடித் தோட்டம் வெப்பத்தைக் குறைப்பதுடன், நச்சு இல்லாத புதிய காய்கறிகளையும் வீட்டிலேயே தருகிறது.\n\nA rooftop garden cools your home naturally and turns unused concrete space into a source of fresh, chemical-free produce."
    ),
    (
        "honey bee flowers",
        "தேனீக்களும் பூச்சிகளும் விவசாயத்தின் நண்பர்கள். தோட்டத்தில் பூச்செடிகளை வளர்ப்பது மகரந்தச் சேர்க்கையை அதிகரிக்கும்.\n\nBees are every farmer's best friend. Planting flowering borders attracts pollinators and boosts vegetable and fruit yields."
    ),
    (
        "rain farm",
        "மழைநீரை சேமித்து விவசாயத்திற்குப் பயன்படுத்துவது கோடைக்கால வறட்சியைச் சமாளிக்க உதவும் சிறந்த வழி.\n\nCapturing rainwater during wet months prepares your farm for dry seasons and keeps groundwater levels healthy."
    ),
    (
        "mango orchard",
        "பூக்கும் காலத்தில் சீரான பராமரிப்பும் இயற்கை பூச்சி விரட்டிகளும் இருந்தால் சுவையான மாம்பழ மகசூல் உறுதி.\n\nProper pruning and natural pest control during the flowering stage pave the way for a sweet, abundant mango harvest."
    ),
    (
        "neem tree leaves",
        "வேப்ப இலைக் கரைசல் மற்றும் வேப்பம் புண்ணாக்கு இயற்கை விவசாயத்தில் சிறந்த பூச்சி விரட்டியாகச் செயல்படுகின்றன.\n\nNeem oil and neem cake are nature's safest pest shields—protecting crops without harming beneficial soil life."
    ),
    (
        "earthworms soil",
        "மண்புழுக்கள் விவசாயிகளின் உண்மையான நண்பர்கள். அவை மண்ணை இலகுவாக்கி, காற்றோட்டத்தையும் வளத்தையும் அதிகரிக்கின்றன.\n\nEarthworms are the silent engineers of fertile soil, naturally aerating the ground and turning organic matter into plant food."
    ),
    (
        "morning farm sunrise",
        "விவசாயி விதைக்கும் ஒவ்வொரு விதையும் உலகின் பசியைப் போக்கும் நம்பிக்கை. இயற்கையைக் காப்போம், விவசாயத்தை வளர்ப்போம்.\n\nEvery seed planted is an investment in the future. Respect the land, support farmers, and grow sustainably."
    ),
]

HASHTAGS = "#SmartGrowDaily #TamilAgriculture #விவசாயம் #இயற்கைவிவசாயம் #AgriWorld #SustainableFarming #OrganicFarming #GardeningTips #FarmLife #Agriculture"


def fetch_unsplash_image(query: str) -> str:
    if not UNSPLASH_ACCESS_KEY:
        raise ValueError("Missing UNSPLASH_ACCESS_KEY environment variable.")

    url = "https://api.unsplash.com/photos/random"
    for candidate in (query, "farming", "agriculture"):
        params = {
            "query": candidate,
            "orientation": "squarish",
            "client_id": UNSPLASH_ACCESS_KEY,
        }
        resp = requests.get(url, params=params, timeout=30)
        if resp.status_code == 404:
            print(f"No Unsplash photo found for '{candidate}', trying fallback...")
            continue
        resp.raise_for_status()
        data = resp.json()
        return data["urls"]["regular"]

    raise RuntimeError(f"No Unsplash photos found for '{query}' or fallback queries.")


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
