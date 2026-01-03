import pyttsx3

def text_to_speech(text):
    """
    text_to_speech function convert text to voice
    :param text:
    :return:
    """
    engine = pyttsx3.init()
    engine.setProperty('rate', 150)  # Speed of speech
    engine.setProperty('volume', 1)  # Volume (0.0 to 1.0)
    voices = engine.getProperty('voices')
    engine.setProperty('voice', voices[0].id)  # Use the first voice (0 for male, 1 for female)

    engine.say(text)
    engine.runAndWait()

