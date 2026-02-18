import sys
from pathlib import Path

root = Path(__file__).parent.parent
sys.path.append(str(root))

from core.voice_inference import VoiceInference


def test_voice_inference():
    vi = VoiceInference()
    # text = vi.wait_for_wake_word()
    # print(f"Recognized text: {text}")
    text = "no, i dont think so i think you should do it yourself and stop asking me to do it for you"
    print(text)
    if vi.tts_voice:
        vi.speak(text)


if __name__ == "__main__":
    test_voice_inference()
