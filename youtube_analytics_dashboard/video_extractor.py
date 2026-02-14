from googleapiclient.discovery import build
import pandas as pd
import isodate

# 🔴 Apni API key daalo
API_KEY = "AIzaSyAitALkU-lw60aGC9KN8jDIWUFII4Cfvg4"

youtube = build("youtube", "v3", developerKey=API_KEY)

def extract_video_metadata(channel_id):

    video_ids = []
    next_page_token = None

    # -----------------------------
    # Step 1: Get All Video IDs (Pagination handled)
    # -----------------------------
    while True:
        request = youtube.search().list(
            part="id",
            channelId=channel_id,
            maxResults=50,
            type="video",
            pageToken=next_page_token
        )
        response = request.execute()

        for item in response.get("items", []):
            video_ids.append(item["id"]["videoId"])

        next_page_token = response.get("nextPageToken")

        if not next_page_token:
            break

    # -----------------------------
    # Step 2: Get Detailed Video Metadata
    # -----------------------------
    video_data = []

    for i in range(0, len(video_ids), 50):
        request = youtube.videos().list(
            part="snippet,statistics,contentDetails",
            id=",".join(video_ids[i:i+50])
        )
        response = request.execute()

        for video in response.get("items", []):
            try:
                duration = video["contentDetails"]["duration"]
                duration_seconds = int(isodate.parse_duration(duration).total_seconds())
            except:
                duration_seconds = 0

            data = {
                "Video_ID": video.get("id"),
                "Title": video["snippet"].get("title"),
                "Description": video["snippet"].get("description"),
                "Publish_Date": video["snippet"].get("publishedAt"),
                "Duration_Seconds": duration_seconds,
                "Views": int(video["statistics"].get("viewCount", 0)),
                "Likes": int(video["statistics"].get("likeCount", 0)),
                "Comments": int(video["statistics"].get("commentCount", 0)),
                "Thumbnail_URL": video["snippet"]["thumbnails"]["default"]["url"]
            }

            video_data.append(data)

    # -----------------------------
    # Step 3: Store in DataFrame
    # -----------------------------
    df = pd.DataFrame(video_data)

    # Save CSV
    df.to_csv("video_metadata.csv", index=False)

    print("✅ Task 5 Completed Successfully!")
    print("CSV file saved as video_metadata.csv")

    return df


# -----------------------------
# Run Script
# -----------------------------
if __name__ == "__main__":
    channel_id = "UC_x5XG1OV2P6uZZ5FSM9Ttw"   # 🔴 Apna channel ID daalo
    extract_video_metadata(channel_id)