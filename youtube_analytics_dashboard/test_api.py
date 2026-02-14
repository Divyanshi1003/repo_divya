from googleapiclient.discovery import build

API_KEY = "AIzaSyAitALkU-lw60aGC9KN8jDIWUFII4Cfvg4"

youtube = build(
    'youtube',
    'v3',
    developerKey=API_KEY
)

request = youtube.channels().list(
    part='snippet,statistics',
    forUsername='GoogleDevelopers'
)

response = request.execute()

print(response)