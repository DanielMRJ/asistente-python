import speech_recognition as sr
import pyttsx3
import datetime
import webbrowser
import os

# Inicializar motor de voz
engine = pyttsx3.init()

def hablar(texto):
    engine.say(texto)
    engine.runAndWait()

def escuchar():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("🎤 Escuchando...")
        r.adjust_for_ambient_noise(source)  # Reducir ruido
        audio = r.listen(source)
    try:
        texto = r.recognize_google(audio, language="es-ES")
        print("👉 Dijiste:", texto)
        return texto.lower()
    except sr.UnknownValueError:
        hablar("No entendí lo que dijiste")
        return ""
    except sr.RequestError:
        hablar("Error con el servicio de reconocimiento")
        return ""

def main():
    hablar("Hola, soy tu asistente. ¿Qué quieres hacer?")
    while True:
        comando = escuchar()

        if "hora" in comando:
            hora = datetime.datetime.now().strftime("%H:%M")
            hablar(f"La hora es {hora}")

        elif "abre youtube" in comando:
            hablar("Abriendo YouTube")
            webbrowser.open("https://youtube.com")

        elif "abre google" in comando:
            hablar("Abriendo Google")
            webbrowser.open("https://google.com")

        elif "cierra" in comando or "salir" in comando:
            hablar("Adiós, hasta luego")
            break

        elif comando != "":
            hablar("No tengo ese comando todavía")

if __name__ == "__main__":
    main()
