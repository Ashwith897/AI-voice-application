import speech_recognition as sr
import pyttsx3
from googletrans import Translator

def speak(text, language='en'):
    engine = pyttsx3.init()
    engine.setProperty('rate', 150)
    voices = engine.getProperty('voices')

    if voices:
        if language == 'en':
            engine.setProperty('voice', voices[0].id)
        else:
            # Use a second voice if available, otherwise fall back to the first one.
            engine.setProperty('voice', voices[1].id if len(voices) > 1 else voices[0].id)

    engine.say(text)
    engine.runAndWait()
    
def speech_to_text():
    recognizer = sr.Recognizer()
    with sr.Microphone() as source:
        print("???? Please speak now in english...")
        audio = recognizer.listen(source)
    
    try:
        text = recognizer.recognize_google(audio, language="en-US")
        print(f"You said: {text}")
        return text
    except sr.UnknownValueError:
        print("Sorry, I could not understand the audio.")
        
    except sr.RequestError as e:
        print(f"Could not request results; {e}")
        return ""

def translate_text(text, target_language='es'):
    translator = Translator()
    translation = translator.translate(text, dest=target_language)
    print(f"???? Translated text: {translation.text}")
    return translation.text

def display_language_options():
    print("Please select a language to translate to:")
    print("1. Hindi (hi)")
    print("2. Tamil (ta)")
    print("3. Telugu (te)")
    print("4. Bengali (bn)")
    print("5. Gujarati (gu)")
    print("6. Marathi (mr)")
    print("7. Malayalam (ml)")
    print("8. Punjabi (pa)")
    
    choice = input("Please select the target language number (1-8): ")
    
    language_dict = {
        '1': 'hi',
        '2': 'ta',
        '3': 'te',
        '4': 'bn',
        '5': 'gu',
        '6': 'mr',
        '7': 'ml',
        '8': 'pa'
    }
    
    return language_dict.get(choice, "es")

def main():
    
    target_language = display_language_options()
    
    original_text = speech_to_text()
    
    if original_text:
        translated_text = translate_text(original_text, target_language=target_language)
        speak(translated_text, language="en")
        
        print("Translation spoken out!")

if __name__ == "__main__":
    main()