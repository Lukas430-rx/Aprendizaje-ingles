import sounddevice as sd
import numpy as np
import scipy.io.wavfile as wav
import speech_recognition as sr
from googletrans import Translator
import random

words_by_level = {
    "facil": ["gato", "perro", "manzana", "leche", "sol", "hola", "libro", "mesa", "agua", "casa", 
        "rojo", "familia", "comida", "hijo", "ciudad"],

    "medio": ["banano", "escuela", "amigo", "ventana", "amarillo", "desayuno", "biblioteca", "bicicleta", "izquierda", "derecha", 
        "pelicula", "invierno", "siguiente", "mensaje", "almuerzo"],

    "dificil": ["tecnologia", "universidad", "informacion", "pronunciacion", "imaginacion", "agency", "desarrollo", "oportunidad", "experiencia", "conocimiento", "responsabilidad", 
        "diferente", "importante", "ambiente", "herramienta", "estructura" ]
}

puntos = 0
errores = 0
translator = Translator()
recognizer = sr.Recognizer()

print("🎮 ¡Bienvenido a Habla Correcto! 🎮")
nivel = input("Elige dificultad (facil, medio, dificil): ").lower()
if nivel not in words_by_level: nivel = "facil"


while errores < 3:
    # Intentamos elegir y traducir la palabra
    palabra_es = random.choice(words_by_level[nivel])
    
    try:
        # Ponemos un tiempo límite (timeout) para que no se quede trabado
        traduccion_obj = translator.translate(palabra_es, src='es', dest='en')
        traduccion = traduccion_obj.text.lower()
    except Exception:
        # Si el traductor falla, saltamos esta palabra y seguimos con otra
        print("🌐 Error de conexión con el traductor. Saltando palabra...")
        continue

    print(f"\n--- 📝 Palabra: {palabra_es.upper()} ---")
    print(f"Puntos: {puntos} | Errores: {errores}/4")
    print("Pronuncia la traducción en inglés en 3... 2... 1...")

   
    duration = 4 
    sample_rate = 44100
    recording = sd.rec(int(duration * sample_rate), samplerate=sample_rate, channels=1, dtype="int16")
    sd.wait() 
    wav.write("output.wav", sample_rate, recording)
    
   
    try:
        with sr.AudioFile("output.wav") as source:
            audio = recognizer.record(source)
        
        texto_dicho = recognizer.recognize_google(audio, language="en-US").lower()
        print(f"🎙️ Escuché: {texto_dicho}")

        if texto_dicho == traduccion:
            print("✅ ¡Correcto, muy bien hecho, sigue asi! +10 puntos")
            puntos += 10
        else:
            print(f"❌ Uyyy, casi, pero La traducción era: {traduccion}")
            errores += 1

    except:
        print("❓ No se entendió el audio. +1 error.")
        errores += 1

print("\n" + "="*20)
print(f"💀 FIN DEL JUEGO 💀")
print(f"Puntuación Total: {puntos}")
print("="*20)
