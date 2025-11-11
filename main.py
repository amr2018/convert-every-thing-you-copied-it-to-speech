import pyttsx3
import pyperclip
import time

def speak_text(text):
    engine = pyttsx3.init()
    engine.setProperty('rate', 178)  # Adjust speech speed
    engine.setProperty('volume', 1.0)  # Max volume
    engine.say(text)
    engine.runAndWait()

def main():
    last_text = ""
    print("🔊 Clipboard-to-Speech is running... (Press Ctrl+C to stop)")
    
    while True:
        try:
            text = pyperclip.paste()
            if text and text != last_text:
                print(f"\n📋 New text detected:\n{text}\n")
                speak_text(text)
                last_text = text
            time.sleep(1)
        except KeyboardInterrupt:
            print("\n🛑 Stopped by user.")
            break
        except Exception as e:
            print(f"⚠️ Error: {e}")
            time.sleep(2)

if __name__ == "__main__":
    main()
