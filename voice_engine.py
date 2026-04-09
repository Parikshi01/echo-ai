from elevenlabs.client import ElevenLabs
from elevenlabs import VoiceSettings
import os

client = ElevenLabs(api_key="sk_5b01d7fccc71c29f17d073581337187e8a73d674503023fa")

# Each personality gets a different voice
PERSONALITY_VOICES = {
    "Abraham Lincoln":    "onwK4e9ZLuTAKqWW03F9",  # Daniel  - deep serious voice
    "Albert Einstein":    "pNInz6obpgDQGcFmaJgB",  # Adam    - intellectual voice
    "Mahatma Gandhi":     "N2lVS1w4EtoT3dr4eOWO",  # Callum  - calm gentle voice
    "Aristotle":          "onwK4e9ZLuTAKqWW03F9",  # Daniel  - wise deep voice
    "Sigmund Freud":      "pNInz6obpgDQGcFmaJgB",  # Adam    - thoughtful voice
    "Winston Churchill":  "VR6AewLTigWG4xSOukaG",  # Arnold  - strong British voice
    "Napoleon Bonaparte": "yoZ06aMxZJJ28mfd3POQ",  # Sam     - commanding voice
    "Isaac Newton":       "onwK4e9ZLuTAKqWW03F9",  # Daniel  - precise voice
    "Nikola Tesla":       "pNInz6obpgDQGcFmaJgB",  # Adam    - visionary voice
    "Karl Marx":          "VR6AewLTigWG4xSOukaG",  # Arnold  - passionate voice
}


def text_to_speech(text: str, personality_name: str) -> str:
    """Convert text to speech and save as audio file"""

    # Get voice for this personality
    voice_id = PERSONALITY_VOICES.get(
        personality_name,
        "onwK4e9ZLuTAKqWW03F9"  # default voice
    )

    # Limit text to 500 characters for free tier
    text_to_speak = text[:500] + "..." if len(text) > 500 else text

    print(f"Generating voice for {personality_name}...")

    # Generate audio
    audio = client.text_to_speech.convert(
        voice_id=voice_id,
        text=text_to_speak,
        model_id="eleven_multilingual_v2",
        voice_settings=VoiceSettings(
            stability=0.5,
            similarity_boost=0.75,
            style=0.0,
            use_speaker_boost=True
        )
    )

    # Save audio file
    os.makedirs("audio", exist_ok=True)
    audio_path = f"audio/{personality_name.lower().replace(' ', '_')}_response.mp3"

    with open(audio_path, "wb") as f:
        for chunk in audio:
            f.write(chunk)

    print(f"Audio saved to {audio_path}")
    return audio_path


if __name__ == "__main__":
    # Test the voice engine
    test_text = "Four score and seven years ago our fathers brought forth a new nation"
    path = text_to_speech(test_text, "Abraham Lincoln")
    print(f"Test audio saved to: {path}")