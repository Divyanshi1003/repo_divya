from googleapiclient.discovery import build

API_KEY = "AIzaSyAitALkU-lw60aGC9KN8jDIWUFII4Cfvg4"   # apni API key yaha paste karo

youtube = build(
    "youtube",
    "v3",
    developerKey=API_KEY
)

request = youtube.channels().list(
    part="snippet,statistics",
    id="UC_x5XG1OV2P6uZZ5FSM9Ttw"   # test channel id
)

response = request.execute()

if "items" not in response or len(response["items"]) == 0:
    print("❌ Invalid Channel ID")
else:
    channel = response["items"][0]

    # Basic Details
    channel_name = channel["snippet"]["title"]
    description = channel["snippet"]["description"]
    published_date = channel["snippet"]["publishedAt"]
    thumbnail_url = channel["snippet"]["thumbnails"]["default"]["url"]

    # Statistics
    subscribers = channel["statistics"]["subscriberCount"]
    total_views = channel["statistics"]["viewCount"]
    total_videos = channel["statistics"]["videoCount"]

    print("📺 Channel Name:", channel_name)
    print("📝 Description:", description)
    print("📅 Channel Created On:", published_date)
    print("🖼️ Thumbnail URL:", thumbnail_url)
    print("👥 Subscribers:", subscribers)
    print("👀 Total Views:", total_views)
    print("🎥 Total Videos:", total_videos)