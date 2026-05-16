import time
import tkinter
import speech_recognition as sr
import pyttsx3
import pyjokes
import pywhatkit
import pyautogui
import os
import cv2
import wikipedia
import easygui as vent
from tkinter import messagebox
listener = sr.Recognizer()
import numpy as np
import json
import subprocess

chistes_usados =[]

def ComandosJson(comando):
    with open("comando.json","r",encoding="utf-8")as archivo:
       datos = json.load(archivo)

    if 'abre' in comando or 'abrir' in comando:
        for index in datos['abre']:
            if index in comando:
                programa = datos['abre'][index]
                subprocess.Popen(programa)
                break

def contarChistes(comando):
    global chistes_usados
    with open("chistes.json", "r", encoding="utf-8") as archivo:
        datos = json.load(archivo)

    chistes= list(datos["chiste"].values())
    if "chiste" in comando.lower():
        disponibles = [chiste for chiste in chistes if chiste not in chistes_usados]
        if not disponibles:
            HablarIA("Ya he contado todos los chistes, Quieres que te los cuente de nuevo?")
            if escucharIA() in ["si", "sí", "claro", "vale"]:
                HablarIA("Perfecto, los contaré de nuevo.")
                chistes_usados = []
                disponibles = chistes
            else:
                HablarIA("De acuerdo, no contaré más chistes por ahora.")
                return
        import random
        chiste = random.choice(disponibles)
        chistes_usados.append(chiste)
        HablarIA(chiste)    
        '''for clave, chiste in datos["chiste"].items():
            if clave in comando.lower():
                HablarIA(chiste)
                return
        
        # Si no coincide ninguna clave, cuenta uno aleatorio
        import random
        chiste = random.choice(list(datos["chiste"].values()))
        HablarIA(chiste)'''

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
                HablarIA("I Dont Speak Pendejo, repite por favor")

def HablarIA(texto):
    hablar = pyttsx3.init()
    voces = hablar.getProperty("voices")
    hablar.setProperty("voice", voces[0].id)
    velocidadVoz = hablar.getProperty("rate")
    hablar.setProperty("rate", velocidadVoz - 50) 
    hablar.say(texto)
    hablar.runAndWait()

def bienvenida():  
    HablarIA("Hola PENDEJO, bienvenido, ¿Que necesita hacer?")

'''def decirChiste():
    chiste = pyjokes.get_joke(language="es",category="neutral")
    HablarIA(chiste)
'''
def abrirYoutube(comando):
    buscar = ''
    op = comando.find("youtube")
    buscar = comando[op + len("youtube")+1:]
    pywhatkit.playonyt(buscar)

def buscarEnGoogle(comando):
    buscar = ''
    op = comando.find("google")
    buscar = comando[op + len("google")+1:]
    pywhatkit.search(buscar)

def buscarWiki(comando):
    wikipedia.set_lang("es")
    op = comando.find("wikipedia")
    buscar = comando[op + len("wikipedia")+1:]
    try:
        resultado = wikipedia.summary(buscar, sentences=4)
        HablarIA(resultado)
    except wikipedia.exceptions.DisambiguationError as e:
        HablarIA("Hay varias opciones para esa búsqueda, por favor sé más específico.")
    except wikipedia.exceptions.PageError:
        HablarIA("No se encontró información sobre ese tema en Wikipedia.")

def capturaPantalla(comando):
    screenshot = pyautogui.screenshot()
    imagen = cv2.cvtColor(np.array(screenshot), cv2.COLOR_RGB2BGR)

    archivo = vent.filesavebox(
        msg='Guardar captura de pantalla',
        title='Guardar captura de pantalla',
        default=f"captura_{time.strftime('%Y-%m-%d_%H-%M-%S')}.png",
        filetypes=["*.png"]
    )

    if archivo:
        # 👉 Respeta el nombre del usuario, pero aseguras la extensión
        if "." not in archivo:
            archivo += ".png"

        cv2.imwrite(archivo, imagen)

        messagebox.showinfo("Éxito", f"Imagen guardada como:\n{archivo}")
        HablarIA("Captura de pantalla tomada y guardada")

        cv2.namedWindow("Captura de Pantalla", cv2.WINDOW_NORMAL)
        cv2.imshow("Captura de Pantalla", imagen)
        cv2.waitKey(0)
        cv2.destroyAllWindows()
    else:
        HablarIA("Captura cancelada")

bienvenida()
while True:
    comando = escucharIA()  
    #HablarIA(comando)
    
    if "salir" in comando:
        HablarIA("Adios mi totonaca")
        break
    
    '''if "chiste" in comando:
        decirChiste()
    '''
    if "youtube" in comando:
        abrirYoutube(comando)
    
    if "camara" in comando:
        HablarIA("Abriendo cámara")
        cap = cv2.VideoCapture(0)
        while True:
            ret, frame = cap.read()
            if not ret:
                break
            cv2.imshow('Cámara', frame)
            if cv2.waitKey(1) & 0xFF == ord('q'):
                break
        cap.release()
        cv2.destroyAllWindows()
    
    if "tomar foto" in comando:
        HablarIA("Tomando foto")
        cap = cv2.VideoCapture(0)
        ret, frame = cap.read()
        if ret:
            cv2.imwrite('foto.jpg', frame)
            HablarIA("Foto tomada y guardada como foto.jpg")
        else:
            HablarIA("No se pudo acceder a la cámara")
        cap.release()
    
    if "navegador" in comando:
        HablarIA("Abriendo navegador")
        os.system("start brave.exe")

    if "google" in comando:
        buscarEnGoogle(comando) 

    if("wikipedia" in comando):
        buscarWiki(comando)

    if ("la hora" in comando):
                hora_actual = time.strftime("%H:%M:%S")
                HablarIA(f"La hora actual es {hora_actual}")
            
    if ("la fecha" in comando):
                fecha_actual = time.strftime("%d/%m/%Y")
                HablarIA(f"La fecha actual es {fecha_actual}")

    if ("captura de pantalla" in comando):
        capturaPantalla(comando)
               
    if('chiste' in comando):
        contarChistes(comando)           