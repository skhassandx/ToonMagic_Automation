import os
import json
import random
import time
from google import genai
from google.genai import types
from config.settings import STORY_DIR

def generate_story():
    print("🧠 Generating Dynamic, Fast-Paced Story using Gemini (With Hook & Fallback)...")
    
    api_key = os.environ.get("GEMINI_API_KEY")
    if not api_key:
        print("❌ CRITICAL ERROR: GEMINI_API_KEY not found!")
        return False

    client = genai.Client(api_key=api_key)

    # 🌟 আপনার দেওয়া ৩০টি সম্পূর্ণ ভিন্ন ক্যাটাগরি
    genres = [
        "খুব হাসির এবং মজার কার্টুন গল্প", "অত্যন্ত ইমোশনাল এবং দুঃখের গল্প (Sad Story)",
        "শিক্ষামূলক এবং নীতিবাক্যমূলক গল্প (Educational)", "বাচ্চাদের মজার ছড়া বা কবিতা (Nursery Rhymes)",
        "খেলাধুলা এবং বন্ধুত্বের গল্প (Sports)", "ইসলামিক শিক্ষামূলক গল্প (Islamic Education)",
        "হাদিস থেকে নেওয়া ছোট্ট শিক্ষামূলক ঘটনা (Hadith Story)", "রূপকথার জাদুকরী গল্প (Fairy Tale)",
        "ভুতের বা রহস্যময় মজার গল্প (Funny Ghost Story)", "সাইন্স ফিকশন বা মহাকাশ ভ্রমণের গল্প (Sci-Fi/Space)",
        "চালাকপদে শিয়াল ও বোকা কুমিরের গল্প (Folk Tale)", "সুপারহিরো বাচ্চাদের সাহসিকতার গল্প (Superhero)",
        "জাদুকরী গাছ ও প্রাণীদের কথা বলার গল্প (Talking Animals)", "গ্রামের সাধারণ জীবন ও মা-বাবার ভালোবাসার গল্প (Village Life)",
        "লোভের পরিণতি নিয়ে শিক্ষামূলক গল্প (Consequences of Greed)", "সততা ও পুরস্কারের গল্প (Honesty & Reward)",
        "স্বাস্থ্য, পরিচ্ছন্নতা ও ভালো অভ্যাসের গল্প (Good Habits)", "টাইম ট্রাভেল বা সময় ভ্রমণের মজার গল্প (Time Travel)",
        "সমুদ্রের নিচের জগৎ ও জলপরীদের গল্প (Mermaids/Underwater)", "বুদ্ধিমান কাক বা পাখির বুদ্ধিদীপ্ত গল্প (Clever Birds)",
        "রাজা, রানী ও রাজকন্যার অ্যাডভেঞ্চার গল্প (Royal Adventure)", "নবী-রাসূলদের জীবনের শিক্ষামূলক ছোট ঘটনা (Prophets' Stories)",
        "অহংকার পতনের মূল- এই বিষয়ের উপর গল্প (Pride/Arrogance)", "পরিবেশ বাঁচানো ও গাছ লাগানোর সচেতনতামূলক গল্প (Environment)",
        "জাদুর পেন্সিল বা জাদুর প্রদীপের মজার ঘটনা (Magic Item)", "স্কুল জীবনের মজার স্মৃতি ও শিক্ষণীয় ঘটনা (School Life)",
        "অলসতার পরিণতি নিয়ে মজার গল্প (Laziness)", "দানশীলতা ও অপরকে সাহায্য করার গল্প (Charity/Helping)",
        "কৃষক ও তার পোষা প্রাণীর বন্ধুত্বের গল্প (Farmer & Pets)", "ভবিষ্যতের আধুনিক দুনিয়া নিয়ে মজার গল্প (Future World)"
    ]
    
    selected_genre = random.choice(genres)
    
    # 🌟 ম্যাজিক ট্রিক: সিন সংখ্যা ৭ থেকে ১৩ এর মধ্যে র‍্যান্ডমলি সিলেক্ট হবে!
    scene_count = random.randint(7, 13) 
    
    # প্রতি সিন আনুমানিক ৪ সেকেন্ড ধরে মোট সময় ক্যালকুলেট করা হচ্ছে (Fast pacing)
    approx_duration = scene_count * 4 

    # 🌟 ডায়নামিক প্রম্পট (The Hook লজিক সহ ছোট ও দ্রুত ন্যারেশন)
    prompt = f"""
    You are a professional YouTube Shorts scriptwriter. Write a short, engaging, and perfectly structured Bengali story script for an approximately {approx_duration}-second YouTube Shorts video. 

    Target Topic/Category: {selected_genre}

    The script must be divided into exactly {scene_count} scenes.

    🔥 CRITICAL RULE FOR SCENE 1 (THE HOOK):
    - The first 3 seconds are crucial! Scene 1 MUST be a "Scroll-Stopper".
    - "narration" for Scene 1: Must start with a shocking, mysterious, or highly energetic hook (e.g., 'কেউ বিশ্বাস করবে না কী ঘটলো!', 'এই জঙ্গলে কেউ ঢোকে না!', 'হঠাৎ আকাশ থেকে পড়লো এক...'). Keep it VERY SHORT.
    - "image_prompt" for Scene 1: Highly vibrant, weird, or surprising visual. Use terms like "extreme close-up", "dramatic lighting", "shocking scene", "ultra-colorful, 3D Pixar style".

    For the rest of the scenes (Scene 2 to End), provide two things:
    1. "narration" (Bengali): A meaningful but VERY SHORT sentence telling the story. Keep it punchy and concise so it fits within 2-3 seconds per scene. Do not use long, complex sentences. Do not use isolated exclamations like "ওমা!", "হায় হায়!", write proper sentences.
    2. "image_prompt" (English): A highly detailed description for an AI image generator to create the scene. Describe the character, action, setting, lighting, and mood. Ensure it perfectly matches the narration. Include style tags like "3D Pixar style, highly detailed, colorful, wide landscape, full body character visible".

    Rules:
    - The story must be in Bengali.
    - Create a clear plot: Hook -> Introduce Problem -> Show a magical/clever solution -> End with a moral or happy conclusion.
    - The output MUST be in valid JSON format only, following the exact structure below. Do not include markdown code blocks.

    JSON Format:
    {{
        "title": "গল্পের একটি আকর্ষণীয় বাংলা টাইটেল",
        "genre": "{selected_genre}",
        "scenes": [
            {{
                "scene_number": 1,
                "narration": "কেউ বিশ্বাস করবে না এই জঙ্গলে কী লুকিয়ে আছে!",
                "image_prompt": "3D Pixar style, extreme close-up of a glowing magical chest with neon colors in a dark mysterious forest, dramatic lighting, highly detailed..."
            }},
            {{
                "scene_number": 2,
                "narration": "ছোট্ট রানা ভুল করে সেই জাদুর বাক্সটি খুলে ফেললো।",
                "image_prompt": "3D Pixar style, cute cartoon boy opening a glowing chest, bright light coming out, wide angle, highly detailed..."
            }}
        ]
    }}
    """

 # 🌟 ১. প্রাইমারি ভেরিফাইড ফ্রি মডেল লিস্ট
    primary_models = [
        "gemini-3.5-flash-lite",
        "gemini-3.1-flash-lite",
        "gemini-2.5-flash-lite",
        "gemini-3.8-flash",
        "gemini-3.6-flash",
        "gemini-3-flash",
        "gemini-4-hydrogen",
    ]

    # 🌟 ২. অটো-ডিসকভারি: API থেকে বর্তমানে সক্রিয় টেক্সট মডেলগুলো অটো খুঁজে বের করা
    discovered_models = []
    try:
        skip_keywords = ("tts", "image", "banana", "embedding", "decision", "transcribe", "robotics", "lyria", "genie", "veo", "pro")
        for m in client.models.list():
            raw_name = getattr(m, "name", "") or ""
            clean_name = raw_name.replace("models/", "")
            methods = getattr(m, "supported_actions", None) or getattr(m, "supported_generation_methods", None) or []

            if "generateContent" in methods and clean_name.startswith("gemini-"):
                lower_name = clean_name.lower()
                if not any(bad in lower_name for bad in skip_keywords):
                    if clean_name not in primary_models and clean_name not in discovered_models:
                        discovered_models.append(clean_name)
    except Exception as list_err:
        print(f"⚠️ Could not auto-fetch model list: {list_err}")

    # প্রাইমারি + অটো-ডিসকভার করা সব মডেল একসাথে
    models_to_try = primary_models + discovered_models
    print(f"📋 Active fallback model queue ({len(models_to_try)} models): {models_to_try}")

    story_path = os.path.join(STORY_DIR, "story.json")

    for attempt in range(2):
        for model_name in models_to_try:
            try:
                print(f"🔄 Attempting with model: {model_name} | Scenes: {scene_count} | Duration: ~{approx_duration}s (Attempt {attempt+1})...")
                response = client.models.generate_content(
                    model=model_name,
                    contents=prompt,
                    config=types.GenerateContentConfig(
                        response_mime_type="application/json",
                        temperature=0.95
                    )
                )

                story_text = (response.text or "").strip()
                if story_text.startswith("```json"):
                    story_text = story_text.replace("```json", "", 1).replace("```", "").strip()
                elif story_text.startswith("```"):
                    story_text = story_text.replace("```", "", 1).replace("```", "").strip()

                story_data = json.loads(story_text)

                with open(story_path, "w", encoding="utf-8") as f:
                    json.dump(story_data, f, ensure_ascii=False, indent=4)

                print(f"✅ Success! Generated with {model_name} | Genre: {selected_genre} | Scenes: {scene_count}")
                return True

            except Exception as e:
                err_str = str(e)
                print(f"⚠️ {model_name} failed: {err_str}")
                # 404 বা কোটা না থাকলে দেরি না করে পরের মডেলে যাবে; 503 হলে ৩ সেকেন্ড থামবে
                if "503" in err_str:
                    time.sleep(3)
                else:
                    time.sleep(1)

    print("❌ Failed to generate story after trying all available models.")
    return False
