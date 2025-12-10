import speech_recognition as sr
import pyttsx3
#Initialize the Text-to Speech Engine
engine=pyttsx3.init()
engine.setProperty('rate' , 200)#speaking rate
#tts function
def speak(text):
    engine.say(text)#Speak the text
    engine.runAndWait()
def get_audio():
    #Initialize the recognizer
    r=sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening...... Speak now")
        #Adjust for Ambient noise
        r.adjust_for_ambient_noise(source)
        audio=r.listen(source)
        try:
            command=r.recognize_google(audio)
            print(f"🗣️ You said:{command}")
            return command.lower()
        except sr.UnknownValueError:
            print("❌Could not understand eroor.❌")
            return ""
        except sr.RequestError as e:
            print(f"API Error: {e}")
            return ""
def respond_command(command):
    if "hello" in command:
        speak("Hello! How can I help you?")
    elif "How are you" in command:
        speak("I am just a program, But yh Thanks for askin'")
    elif "What is your name?":
       speak("My name is Incognito")
    elif "exit" in command or "quit" in command:
        speak("Goodbye!")
        return False
    else:
        speak("I am Sorry, I did not get that.")
    return True
def main():
    speak("Voice assistant activated. How can Incognito help you?")
    while True:
        command=get_audio()
        if command:
            if not respond_command(command):
                break
if __name__=="__main__":
    main()

        


