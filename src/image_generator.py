import os
import json
import time
import base64
import requests
from io import BytesIO
from PIL import Image, ImageFilter
from config.settings import IMAGES_DIR

# স্ক্রিনশটে দৃশ্যমান Cloudflare-hosted Text-to-Image মডেলগুলোর Copy ID এখানে বসান
# (নিচের ID-গুলো সাধারণ ফরম্যাট অনুযায়ী দেওয়া; আপনার Copy ID বাটনে ক্লিক করে সঠিক ID মিলিয়ে নেবেন)
ACTIVE_IMAGE_MODELS = [
    "@cf/black-forest-labs/flux-2-klein-9b",
    "@cf/black-forest-labs/flux-1-schnell",
    "@cf/black-forest-labs/flux-2-klein-4b",
    "@cf/black-forest-labs/flux-2-dev",
    "@cf/leonardo/phoenix-1.0",
    "@cf/leonardo/lucid-origin",
]


def generate_images(story_path):
    print("🎨 Generating Images using Cloudflare Workers AI...")

    with open(story_path, "r", encoding="utf-8") as f:
        story_data = json.load(f)

    account_id = os.environ.get("CLOUDFLARE_ACCOUNT_ID")
    api_token = os.environ.get("CLOUDFLARE_API_TOKEN")

    if not account_id or not api_token:
        print("❌ CRITICAL ERROR: Cloudflare credentials (Account ID or Token) not found in GitHub Secrets!")
        return False

    images_success = True
    headers = {"Authorization": f"Bearer {api_token}"}

    for scene in story_data["scenes"]:
        scene_num = scene["scene_number"]
        img_path = os.path.join(IMAGES_DIR, f"scene_{scene_num}.jpg")

        if os.path.exists(img_path):
            print(f"⏭️ Scene {scene_num} already exists. Skipping...")
            continue

        raw_prompt = scene.get("image_prompt", "A cute cartoon character")
        enhanced_prompt = (
            f"3D Pixar style, masterpiece, highly detailed, vibrant colors, "
            f"{raw_prompt}, wide angle shot, full body"
        )

        image_downloaded = False

        for model in ACTIVE_IMAGE_MODELS:
            url = f"https://api.cloudflare.com/client/v4/accounts/{account_id}/ai/run/{model}"

            for attempt in range(2):
                try:
                    print(f"🔄 Trying Cloudflare AI ({model}) for Scene {scene_num} (Attempt {attempt + 1})...")
                    response = requests.post(
                        url,
                        headers=headers,
                        json={"prompt": enhanced_prompt},
                        timeout=60,
                    )

                    if response.status_code == 200:
                        content_type = response.headers.get("Content-Type", "")
                        if "application/json" in content_type:
                            data = response.json()
                            b64_img = (data.get("result") or {}).get("image")
                            if not b64_img:
                                raise ValueError(f"Unexpected JSON response from Cloudflare: {data}")
                            img_bytes = base64.b64decode(b64_img)
                            original_img = Image.open(BytesIO(img_bytes)).convert("RGB")
                        else:
                            original_img = Image.open(BytesIO(response.content)).convert("RGB")

                        target_width, target_height = 1080, 1920

                        # সিনেমাটিক ব্লার প্যাডিং
                        fg_img = original_img.resize((1080, 1080))
                        bg_img = original_img.resize((target_width, target_height))
                        bg_img = bg_img.filter(ImageFilter.GaussianBlur(radius=35))

                        y_offset = (target_height - 1080) // 2
                        bg_img.paste(fg_img, (0, y_offset))

                        bg_img.save(img_path, "JPEG", quality=95)

                        print(f"✅ Scene {scene_num} image saved successfully using {model}!")
                        image_downloaded = True
                        break

                    elif response.status_code == 410:
                        print(f"⚠️ Model deprecated (410): {model}. Moving to next model...")
                        break
                    else:
                        print(f"⚠️ Cloudflare Error {response.status_code}: {response.text}")
                        time.sleep(4)

                except Exception as e:
                    print(f"⚠️ Request failed on {model}: {e}. Retrying...")
                    time.sleep(4)

            if image_downloaded:
                break

        if not image_downloaded:
            print(f"❌ CRITICAL ERROR: Failed to generate image for Scene {scene_num}")
            images_success = False
            break

    return images_success
