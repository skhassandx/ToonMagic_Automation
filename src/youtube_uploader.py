import os
import datetime
from googleapiclient.discovery import build
from googleapiclient.http import MediaFileUpload
from google.oauth2.credentials import Credentials

# 🌟 আপনার ৭টি প্লেলিস্টের রিয়েল আইডি (Smart Dictionary)
PLAYLISTS = {
    "moral": "PLZU3yfpAHzEM",      
    "ghost": "PLOSv98OMol24",      
    "adventure": "PLAuLcFlAf_Jo",  
    "animal": "PLRYQPRJmPGkM",     
    "islamic": "PLJQRqIqH37EY",    
    "funny": "PLTM7bJwT8Rv8",      
    "fairy": "PLccn5jUqTKAk"       
}

def auto_detect_playlist(title, description):
    text = (title + " " + description).lower()
    
    if any(word in text for word in ["ভূত", "ghost", "ভয়ংকর", "রহস্য", "bhoot", "bhut", "scary"]):
        return PLAYLISTS["ghost"], "ভুতের ও রহস্যের গল্প 👻"
    elif any(word in text for word in ["ইসলাম", "নবী", "আল্লাহ", "islamic", "হাদিস", "islam", "muslim"]):
        return PLAYLISTS["islamic"], "ইসলামিক শিক্ষামূলক গল্প 🕌"
    elif any(word in text for word in ["পশু", "পাখি", "animal", "শিয়াল", "বাঘ", "টুনি", "কাক", "fox", "bird"]):
        return PLAYLISTS["animal"], "পশুপাখিদের মজার গল্প 🐾"
    elif any(word in text for word in ["মজা", "হাসি", "funny", "কমেডি", "mojar", "hasi"]):
        return PLAYLISTS["funny"], "হাসির ও মজার কার্টুন 🤣"
    elif any(word in text for word in ["অ্যাডভেঞ্চার", "মহাকাশ", "adventure", "sci-fi", "এলিয়েন", "space", "magic"]):
        return PLAYLISTS["adventure"], "অ্যাডভেঞ্চার ও সাই-ফাই 🚀"
    elif any(word in text for word in ["শিক্ষা", "নীতি", "moral", "উপদেশ", "shikkha", "niti"]):
        return PLAYLISTS["moral"], "শিক্ষামূলক ও নীতিকথা 📚"
    else:
        return PLAYLISTS["fairy"], "রূপকথা ও জাদুকরী গল্প ✨"

def upload_to_youtube(video_path, title, description, playlist_id=None):
    print("🚀 Uploading to YouTube with Failsafe AI Disclosure & Best SEO...")
    
    client_id = os.environ.get("YOUTUBE_CLIENT_ID")
    client_secret = os.environ.get("YOUTUBE_CLIENT_SECRET")
    refresh_token = os.environ.get("YOUTUBE_REFRESH_TOKEN")

    if not all([client_id, client_secret, refresh_token]):
        raise Exception("❌ CRITICAL: YouTube API Secrets (Client ID, Secret, or Refresh Token) are missing in GitHub!")

    try:
        creds = Credentials(
            token=None,
            refresh_token=refresh_token,
            token_uri="https://oauth2.googleapis.com/token",
            client_id=client_id,
            client_secret=client_secret,
            scopes=["https://www.googleapis.com/auth/youtube.upload", "https://www.googleapis.com/auth/youtube"]
        )

        youtube = build("youtube", "v3", credentials=creds)
        today_iso = datetime.datetime.utcnow().isoformat() + 'Z'

        viral_tags = [
            "bangla cartoon", "bangla golpo", "bengali fairy tales", 
            "cartoon bangla", "kids cartoon", "rupkothar golpo", 
            "trending shorts", "bangla moral stories", "tunir golpo", 
            "bengali stories", "bangla animation", "shialer golpo", 
            "bhooter golpo", "bangla cartoon 2026", "bangla short film", 
            "chotoder golpo", "bengali cartoon", "bangla mojar golpo", 
            "animal cartoon bangla", "notun bangla golpo", "bangla golpo cartoon", 
            "3d animation bangla", "mojar cartoon bangla", "thakurmar jhuli",
            "shorts feed"
        ]

        final_title = f"{title[:70]} ✨ | Bangla Cartoon #Shorts"
        
        final_description = f"""{description}

আজকের দারুণ মজার বাংলা কার্টুন গল্পে আপনাদের স্বাগতম! 🌟 আমাদের 'ToonMagic Bangla' চ্যানেলে আমরা প্রতিদিন নতুন শিক্ষামূলক, মজার এবং রূপকথার জাদুকরী গল্প নিয়ে আসি। 3D অ্যানিমেশন গল্পগুলো শুধু আনন্দই দেয় না, বরং ভালো শিক্ষাও দেয়। 

ভিডিওটি ভালো লাগলে অবশ্যই লাইক দিন, বন্ধুদের সাথে শেয়ার করুন এবং আমাদের চ্যানেলটি সাবস্ক্রাইব করে বেল আইকনটি বাজিয়ে দিন! 

🔥 Top Queries Solved in This Video:
- Bangla Cartoon 2026
- Rupkothar Golpo Shorts
- Thakurmar Jhuli Animation
- Bengali Fairy Tales New
- Bangla Moral Stories

#BanglaCartoon #BengaliFairyTales #BanglaGolpo #MoralStories #Shorts #ToonMagicBangla #KidsCartoon #RupkotharGolpo #BengaliStory
"""

        body = {
            'snippet': {
                'title': final_title,
                'description': final_description,
                'tags': viral_tags,
                'categoryId': '1', 
                'defaultLanguage': 'bn',
                'defaultAudioLanguage': 'bn'
            },
            'status': {
                'privacyStatus': 'public',
                'madeForKids': False,               
                'selfDeclaredMadeForKids': False,
                'selfDeclaredSyntheticMedia': True  # 🌟 AI Use Disclosure
            },
            'recordingDetails': {
                'recordingDate': today_iso,
                'locationDescription': 'Bangladesh',  
                'location': {
                    'latitude': 23.8103,
                    'longitude': 90.4125
                }
            }
        }

        # 📤 ভিডিও আপলোড প্রসেস (With Failsafe Fallback)
        try:
            print("⏳ Attempting upload WITH AI Disclosure...")
            media = MediaFileUpload(video_path, chunksize=-1, resumable=True, mimetype='video/mp4')
            request = youtube.videos().insert(part="snippet,status,recordingDetails", body=body, media_body=media)
            response = request.execute()
        except Exception as e:
            print(f"⚠️ Upload with AI Disclosure failed (API compatibility issue). Error: {e}")
            print("🔄 Retrying immediately WITHOUT the AI Disclosure toggle...")
            
            # টগলটি মুছে ফেলে পুনরায় আপলোডের চেষ্টা
            if 'selfDeclaredSyntheticMedia' in body['status']:
                del body['status']['selfDeclaredSyntheticMedia']
                
            media = MediaFileUpload(video_path, chunksize=-1, resumable=True, mimetype='video/mp4')
            request = youtube.videos().insert(part="snippet,status,recordingDetails", body=body, media_body=media)
            response = request.execute()
        
        video_id = response.get('id')
        print(f"✅ BINGO! Video Successfully Uploaded! URL: https://youtu.be/{video_id}")

        # 🧠 অটো-ডিটেক্ট প্লেলিস্ট লজিক কল করা
        target_playlist_id, playlist_name = auto_detect_playlist(title, description)

        try:
            print(f"📂 Auto-routing video to category: {playlist_name} (ID: {target_playlist_id})...")
            playlist_body = {
                'snippet': {
                    'playlistId': target_playlist_id,
                    'resourceId': {
                        'kind': 'youtube#video',
                        'videoId': video_id
                    }
                }
            }
            youtube.playlistItems().insert(part="snippet", body=playlist_body).execute()
            print(f"✅ Video successfully saved ONLY to '{playlist_name}' playlist!")
        except Exception as e:
            print(f"⚠️ Video uploaded, but failed to add to playlist '{playlist_name}': {e}")

        return video_id

    except Exception as e:
        print(f"❌ YouTube Upload Failed entirely: {e}")
        raise e
