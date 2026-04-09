import requests
import os
import time
from PIL import Image
import io

DID_API_KEY = "cGFyaWtzaGl0bW9pbjI5NkBnbWFpbC5jb20:QeRUvxfzCkhs1HMaoOpuP"
DID_API_URL = "https://api.d-id.com"

# AI generated photos for these 6 personalities
PERSONALITY_PHOTOS = {
    "Abraham Lincoln":    "photos/abraham_lincoln.jpg",
    "Albert Einstein":    "photos/albert_einstein.jpg",
    "Aristotle":          "photos/aristotle.jpg",
    "Mahatma Gandhi":     "photos/mahatma_gandhi.jpg",
    "Sigmund Freud":      "photos/sigmund_freud.jpg",
    "Winston Churchill":  "photos/winston_churchill.jpg",
}

# D-ID avatars for remaining 4 personalities
PERSONALITY_PRESENTERS = {
    "Napoleon Bonaparte": "v2_public_dylan_grey_suite_green_screen_1@KHlzCjIFiH",
    "Isaac Newton":       "v2_public_Adam@Vi4KIk7aOG",
    "Karl Marx":          "v2_public_frank_grey_suite_green_screen@BjMgHTdAhG",
    "Nikola Tesla":       "v2_public_jack@hOMV94SahG",
}


def prepare_image(image_path: str) -> bytes:
    img = Image.open(image_path)
    img = img.convert("RGB")
    img = img.resize((512, 512))
    buffer = io.BytesIO()
    img.save(buffer, format="JPEG", quality=95)
    buffer.seek(0)
    return buffer.read()


def upload_image_to_did(image_path: str, headers: dict) -> str:
    print("Uploading AI portrait to D-ID...")
    image_data = prepare_image(image_path)

    upload_headers = {
        "Authorization": headers["Authorization"],
        "accept": "application/json"
    }

    files = {
        "image": (
            os.path.basename(image_path),
            image_data,
            "image/jpeg"
        )
    }

    response = requests.post(
        f"{DID_API_URL}/images",
        headers=upload_headers,
        files=files,
        timeout=30
    )

    print(f"Image upload status: {response.status_code}")
    print(f"Image upload response: {response.text}")

    if response.status_code == 201:
        image_url = response.json().get("url")
        print(f"Image uploaded: {image_url}")
        return image_url

    print("Image upload failed")
    return None


def upload_audio_to_did(audio_path: str, headers: dict) -> str:
    upload_headers = {
        "Authorization": headers["Authorization"],
        "accept": "application/json"
    }

    with open(audio_path, "rb") as f:
        files = {
            "audio": (
                os.path.basename(audio_path),
                f,
                "audio/mpeg"
            )
        }
        response = requests.post(
            f"{DID_API_URL}/audios",
            headers=upload_headers,
            files=files,
            timeout=30
        )

    if response.status_code == 201:
        return response.json().get("url")
    print(f"Audio upload failed: {response.text}")
    return None


def create_video_with_photo(image_url: str, audio_url: str,
                             personality_name: str, headers: dict) -> str:
    payload = {
        "source_url": image_url,
        "script": {
            "type": "audio",
            "audio_url": audio_url
        },
        "config": {
            "fluent": True,
            "pad_audio": 0.0,
            "stitch": True
        }
    }

    response = requests.post(
        f"{DID_API_URL}/talks",
        headers=headers,
        json=payload,
        timeout=30
    )

    print(f"Talks status: {response.status_code}")

    if response.status_code != 201:
        print(f"Talks error: {response.text}")
        return None

    talk_id = response.json().get("id")
    print(f"Video started. ID: {talk_id}")

    for i in range(30):
        time.sleep(3)
        status_response = requests.get(
            f"{DID_API_URL}/talks/{talk_id}",
            headers=headers
        )
        status_data = status_response.json()
        status = status_data.get("status")
        print(f"Status: {status}")

        if status == "done":
            video_url = status_data.get("result_url")
            os.makedirs("videos", exist_ok=True)
            video_path = f"videos/{personality_name.lower().replace(' ', '_')}_response.mp4"
            video_response = requests.get(video_url)
            with open(video_path, "wb") as f:
                f.write(video_response.content)
            print(f"Video saved to: {video_path}")
            return video_path

        elif status == "error":
            print(f"Video failed: {status_data}")
            return None

    return None


def create_video_with_presenter(presenter_id: str, audio_url: str,
                                 personality_name: str, headers: dict) -> str:
    payload = {
        "presenter_id": presenter_id,
        "script": {
            "type": "audio",
            "audio_url": audio_url
        },
        "config": {
            "fluent": True,
            "pad_audio": 0.0
        }
    }

    response = requests.post(
        f"{DID_API_URL}/clips",
        headers=headers,
        json=payload,
        timeout=30
    )

    print(f"Clips status: {response.status_code}")

    if response.status_code != 201:
        print(f"Clips error: {response.text}")
        return None

    clip_id = response.json().get("id")
    print(f"Video started. ID: {clip_id}")

    for i in range(30):
        time.sleep(3)
        status_response = requests.get(
            f"{DID_API_URL}/clips/{clip_id}",
            headers=headers
        )
        status_data = status_response.json()
        status = status_data.get("status")
        print(f"Status: {status}")

        if status == "done":
            video_url = status_data.get("result_url")
            os.makedirs("videos", exist_ok=True)
            video_path = f"videos/{personality_name.lower().replace(' ', '_')}_response.mp4"
            video_response = requests.get(video_url)
            with open(video_path, "wb") as f:
                f.write(video_response.content)
            print(f"Video saved to: {video_path}")
            return video_path

        elif status == "error":
            print(f"Video failed: {status_data}")
            return None

    return None


def create_talking_video(audio_path: str, personality_name: str) -> str:
    if not os.path.exists(audio_path):
        print(f"No audio found at {audio_path}")
        return None

    print(f"Creating talking video for {personality_name}...")

    headers = {
        "Authorization": f"Basic {DID_API_KEY}",
        "Content-Type": "application/json",
        "accept": "application/json"
    }

    # Upload audio first
    audio_url = upload_audio_to_did(audio_path, headers)
    if not audio_url:
        print("Failed to upload audio")
        return None

    print("Audio uploaded successfully!")

    # Check if this personality has an AI photo
    photo_path = PERSONALITY_PHOTOS.get(personality_name)

    if photo_path and os.path.exists(photo_path):
        # Use AI photo
        print(f"Using AI portrait for {personality_name}")
        image_url = upload_image_to_did(photo_path, headers)

        if image_url:
            video_path = create_video_with_photo(
                image_url, audio_url, personality_name, headers
            )
            if video_path:
                return video_path

    # Use D-ID avatar
    presenter_id = PERSONALITY_PRESENTERS.get(
        personality_name,
        "v2_public_Adam@0GLJgELXjc"  # default avatar
    )
    print(f"Using D-ID avatar for {personality_name}")
    return create_video_with_presenter(
        presenter_id, audio_url, personality_name, headers
    )


if __name__ == "__main__":
    audio_path = "audio/abraham_lincoln_response.mp3"
    video_path = create_talking_video(audio_path, "Abraham Lincoln")
    if video_path:
        print(f"Success! Video saved to: {video_path}")
