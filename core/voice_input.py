import speech_recognition as sr


def listen_answer(timeout=10, phrase_time_limit=30):
    """
    Listen to user's voice and convert to text.
    timeout: seconds to wait for speech to start
    phrase_time_limit: max seconds for the answer
    """
    recognizer = sr.Recognizer()

    try:
        with sr.Microphone() as source:
            # Adjust for ambient noise
            recognizer.adjust_for_ambient_noise(source, duration=1)

            # Listen for answer
            audio = recognizer.listen(
                source,
                timeout=timeout,
                phrase_time_limit=phrase_time_limit
            )

        # Convert speech to text using Google
        text = recognizer.recognize_google(audio)
        return text

    except sr.WaitTimeoutError:
        return None
    except sr.UnknownValueError:
        return None
    except sr.RequestError as e:
        print(f"Speech recognition error: {e}")
        return None
    except Exception as e:
        print(f"Voice input error: {e}")
        return None


def check_microphone():
    """Check if microphone is available."""
    try:
        with sr.Microphone() as source:
            return True
    except Exception:
        return False