import speech_recognition as sr
import pyttsx3
import cv2
from openai import OpenAI
import pyjokes
listener = sr.Recognizer()
def escucharIA():
    while True:
        with sr.Microphone() as source:
            print("Escuchando...")
            audio = listener.listen(source, phrase_time_limit=5)
            try:
                print("Reconociendo...")
                comando = listener.recognize_google(audio, language="es-ES")
                #print(comando)
                return comando.lower()
            except:
                print('no entendi')
                HablarIA("I Dont Speak Chiapaneco, repite por favor")

def HablarIA(texto):
    hablar = pyttsx3.init()
    voces = hablar.getProperty("voices")
    hablar.setProperty("voice", voces[0].id)
    velocidadVoz = hablar.getProperty("rate")
    hablar.setProperty("rate", velocidadVoz - 50) 
    hablar.say(texto)
    hablar.runAndWait()

def decirChiste():
    chiste = pyjokes.get_joke(language="es",category="neutral")
    HablarIA(chiste)

client = OpenAI(api_key="")    
client1 = OpenAI(api_key="",base_url="https://api.deepseek.com")
#HablarIA("Hola, ¿Que necesita hacer?")
def buscarIA(comando):
    respuesta = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "user", "content": comando}
        ]
    )
    return respuesta.choices[0].message.content
def buscarIA2(comando):
    respuesta = client1.chat.completions.create(
        model="deepseek-chat",
        messages=[
            {"role": "user", "content": comando}
        ]
    )
    return respuesta.choices[0].message.content        
while True:
    print("Primer Ciclo")
    comando = None
    comando = escucharIA()
    if "bolillo" in comando:
        HablarIA("Hola Soy Bolillo, Tu IA del Bienestar, ¿En que puedo ayudarte?")
        while True:
            print("Segundo Ciclo")
            comando = None
            comando = escucharIA()
            if "chiste" in comando:
                decirChiste()
                break
            if "buscar" in comando or "Busca" in comando or "que es" in comando or "investigar" in comando:
                respuesta = buscarIA(comando)
                HablarIA(respuesta)
                break
            else:
                respuesta = buscarIA(comando)
                HablarIA(respuesta)
                break