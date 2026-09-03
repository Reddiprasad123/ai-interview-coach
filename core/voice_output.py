import os
import tempfile
import time
import subprocess


def speak_text(text, voice_gender="Female"):
    if not text:
        return False

    clean_text = (
        str(text)
        .replace("*", "")
        .replace("#", "")
        .replace("_", "")
        .replace('"', "")
        .replace("'", "")
        .strip()
    )

    if not clean_text:
        return False

    if voice_gender == "Male":
        return _speak_male(clean_text)
    else:
        return _speak_female(clean_text)


def _speak_female(text):
    """Google TTS — British female voice."""
    try:
        from gtts import gTTS
        import pygame

        with tempfile.NamedTemporaryFile(delete=False, suffix=".mp3") as tmp:
            tmp_path = tmp.name

        gTTS(text=text, lang="en", tld="co.uk", slow=False).save(tmp_path)
        _play_audio(tmp_path)
        return True

    except Exception as e:
        print(f"Female voice error: {e}")
        return False


def _speak_male(text):
    """Windows SAPI — Microsoft David male voice."""
    try:
        ps_script = f"""
Add-Type -AssemblyName System.Speech
$synth = New-Object System.Speech.Synthesis.SpeechSynthesizer
$synth.SelectVoice('Microsoft David Desktop')
$synth.Rate = -2
$synth.Volume = 100
$synth.Speak('{text}')
$synth.Dispose()
"""
        result = subprocess.run(
            ["powershell", "-Command", ps_script],
            capture_output=True,
            text=True,
            timeout=30
        )

        if result.returncode == 0:
            return True
        else:
            print(f"PowerShell error: {result.stderr}")
            return _speak_female(text)

    except Exception as e:
        print(f"Male voice error: {e}")
        return _speak_female(text)


def _play_audio(tmp_path):
    """Play MP3 using pygame."""
    try:
        import pygame

        pygame.mixer.pre_init(frequency=44100, size=-16, channels=2, buffer=512)
        pygame.mixer.init()
        pygame.mixer.music.load(tmp_path)
        pygame.mixer.music.set_volume(1.0)
        pygame.mixer.music.play()

        while pygame.mixer.music.get_busy():
            time.sleep(0.05)

        pygame.mixer.music.stop()
        pygame.mixer.quit()

        if os.path.exists(tmp_path):
            os.unlink(tmp_path)

    except Exception as e:
        print(f"Audio play error: {e}")


def stop_speaking():
    """Stop currently playing audio."""
    try:
        import pygame
        if pygame.mixer.get_init():
            pygame.mixer.music.stop()
            pygame.mixer.quit()
    except Exception as e:
        print(f"Stop error: {e}")