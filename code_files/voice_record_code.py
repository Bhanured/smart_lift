from code_files.text_to_speech_code import text_to_speech
import speech_recognition as sr

def listen_to_voice():
    """
    listen_to_voice function record the user voice and convert to text
    :return:
    """
    recognizer = sr.Recognizer()
    with sr.Microphone() as source:
        text_to_speech("Listening for your response...")
        print("Listening...")
        try:
            audio = recognizer.listen(source, timeout=5, phrase_time_limit=3)
            response = recognizer.recognize_google(audio)
            print(f"You said: {response}")
            return response
        except sr.UnknownValueError:
            text_to_speech("Sorry, I didn't understand that.")
        except sr.RequestError:
            text_to_speech("Sorry, there was an issue with the speech recognition service.")
        except sr.WaitTimeoutError:
            text_to_speech("No response detected.")
    return ""


