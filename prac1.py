import cv2
import pytesseract
import pyttsx3
pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

voz = pyttsx3.init()
voz.setProperty("rate", 150)
voz.setProperty("volume", 1.0)
voz.setProperty("voice", "spanish-latin-am")
voices = voz.getProperty("voices")

texto = cv2.imread("1.png")
gris = cv2.cvtColor(texto,cv2.COLOR_BGR2GRAY)
salida = pytesseract.image_to_string(gris)
voz.say(salida)
voz.runAndWait()
print(salida)