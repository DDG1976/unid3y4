import cv2
import face_recognition

def HablarIA(texto):
    import pyttsx3
    engine = pyttsx3.init()
    engine.say(texto)
    engine.runAndWait()

caras =[]
nombres = []

persona1 = face_recognition.load_image_file("aa.jpg") 
persona2 = face_recognition.load_image_file("aaa.jpg")

if face_recognition.face_encodings(persona1) != []:
    cara_persona1 = face_recognition.face_encodings(persona1)[0]
    caras.append(cara_persona1)
    nombres.append("persona1")

if face_recognition.face_encodings(persona2) != []:
    cara_persona2 = face_recognition.face_encodings(persona2)[0]
    caras.append(cara_persona2)
    nombres.append("persona2")

camara = cv2.VideoCapture(0)
while True:
    ret, frame = camara.read()
    if not ret:
        break

caras_encontradas = face_recognition.face_locations(frame)
caras_codificadas = face_recognition.face_encodings(frame, caras_encontradas)
for (arriba, derecha, abajo, izquierda), cara_codificada in zip(caras_encontradas, caras_codificadas):
    coincidencias = face_recognition.compare_faces(caras, cara_codificada)
    nombre = "Desconocido"
    if True in coincidencias:
        indice = coincidencias.index(True)
        nombre = nombres[indice]
    cv2.rectangle(frame, (izquierda, arriba), (derecha, abajo), (0, 255, 0), 2)
    cv2.putText(frame, nombre, (izquierda, arriba - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.9, (0, 255, 0), 2)
    HablarIA(f'El nombre de la persona es {nombre}')

    cv2.imshow("Reconocimiento Facial", frame)
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break
camara.release()
cv2.destroyAllWindows()    