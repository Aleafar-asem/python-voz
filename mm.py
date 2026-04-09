import sounddevice as sd
import numpy as np
import scipy.io.wavfile as wav
import speech_recognition as sr
from googletrans import Translator
import random
import time
import threading
import winsound

# ==============================
# 🎮 CONFIGURACIÓN
# ==============================

niveles = {
    "1": {"nombre": "Fácil 🟢", "tiempo": 5, "vidas": 5},
    "2": {"nombre": "Normal 🟡", "tiempo": 4, "vidas": 3},
    "3": {"nombre": "Difícil 🔴", "tiempo": 3, "vidas": 2}
}

palabras = [
    "gato", "zanahoria", "manzana", "jugo",
    "perro", "casa", "comida", "escuela", "leche", "sol",
    "platano", "escuela", "amigo", "ventana", "amarillo",
    "tecnologia", "universidad", "informacion", "pronunciacion", "imaginacion"
]

translator = Translator()
recognizer = sr.Recognizer()

# ==============================
# ⏱️ TEMPORIZADOR
# ==============================

def mostrar_timer(duracion):
    for i in range(duracion, 0, -1):
        print(f"⏱️ Tiempo: {i}s", end="\r")
        time.sleep(1)
    print("⏱️ Tiempo terminado!     ")

# ==============================
# 🎤 GRABAR AUDIO
# ==============================

def grabar_audio(duracion):
    print("\n🎙️ Habla ahora...")

    timer_thread = threading.Thread(target=mostrar_timer, args=(duracion,))
    timer_thread.start()

    recording = sd.rec(int(duracion * 44100), samplerate=44100, channels=1)
    sd.wait()

    timer_thread.join()

    recording = (recording * 32767).astype(np.int16)
    wav.write("audio.wav", 44100, recording)

    print("\n✅ Grabación terminada")

# ==============================
# 🧠 RECONOCER AUDIO
# ==============================

def reconocer_audio():
    with sr.AudioFile("audio.wav") as source:
        audio = recognizer.record(source)

    try:
        texto = recognizer.recognize_google(audio, language="en-US")
        print("🗣️ Dijiste:", texto)
        return texto.lower()
    except:
        print("❌ No se entendió el audio")
        return ""

# ==============================
# 🔊 SONIDOS
# ==============================

def sonido_correcto():
    winsound.Beep(1000, 300)

def sonido_incorrecto():
    winsound.Beep(400, 500)

# ==============================
# 🎮 SELECCIÓN DIFICULTAD
# ==============================

def seleccionar_dificultad():
    print("\n🎮 ELIGE DIFICULTAD")
    for key, val in niveles.items():
        print(f"{key}. {val['nombre']} (❤️ {val['vidas']} | ⏱️ {val['tiempo']}s)")

    while True:
        opcion = input("👉 Elige (1/2/3): ")
        if opcion in niveles:
            return niveles[opcion]
        else:
            print("❌ Opción inválida")

# ==============================
# 🕹️ JUEGO
# ==============================

def jugar():
    dificultad = seleccionar_dificultad()
    vidas = dificultad["vidas"]
    tiempo = dificultad["tiempo"]
    puntos = 0

    print("\n🚀 ¡Empieza el juego!")
    print("💡 Escribe 'nivel' para cambiar dificultad")
    print("💡 Escribe 'salir' para terminar")

    while True:

        # 🛑 revisar vidas
        if vidas <= 0:
            break

        palabra = random.choice(palabras)
        traduccion = translator.translate(palabra, src="es", dest="en").text.lower()

        print("\n📢 Traduce:")
        print("👉", palabra)

        accion = input("⏎ ENTER para hablar | 'nivel' | 'salir': ").lower()

        # 🔄 CAMBIAR NIVEL
        if accion == "nivel":
            dificultad = seleccionar_dificultad()
            vidas = dificultad["vidas"]
            tiempo = dificultad["tiempo"]
            print("🔄 Nivel cambiado!")
            continue

        # 🚪 SALIR
        if accion == "salir":
            print("👋 Saliendo del juego...")
            return

        # 🎤 JUGAR NORMAL
        grabar_audio(tiempo)
        respuesta = reconocer_audio()

        print("💡 Correcta:", traduccion)

        if respuesta == traduccion:
            print("✅ ¡Correcto!")
            sonido_correcto()
            puntos += 10
        else:
            print("❌ Incorrecto")
            sonido_incorrecto()
            vidas -= 1

        print(f"❤️ {vidas} | ⭐ {puntos}")

    # ==============================
    # 🛑 FIN DEL JUEGO
    # ==============================
    print("\n💀 GAME OVER")
    print(f"🏆 Puntaje: {puntos}")

# ==============================
# 🔁 LOOP
# ==============================

print("===================================")
print("🎤 JUEGO DE VOZ 🎤")
print("===================================")

while True:
    jugar()

    otra = input("\n¿Jugar otra vez? (si/no): ")
    if otra.lower() != "si":
        print("👋 ¡Gracias por jugar!")
        break

print("Hello world!")
print ("holaaaaaaaaaa")