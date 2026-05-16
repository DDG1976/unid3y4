import cv2
import mediapipe as mp

mp_cara_mesh = mp.solutions.face_mesh
face_mesh = mp_cara_mesh.FaceMesh(max_num_faces=2, refine_landmarks = True)
dibujo_mesh = mp.solutions.drawing_utils
aspecto = dibujo_mesh.DrawingSpec(thickness = 1, circle_radius = 1)

camara = cv2.VideoCapture(0)
while True:
    r, frame = camara.read()
    if not r:
        break
    frame = cv2.flip(frame, 1)
    frame_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    resultados = face_mesh.process(frame_rgb)
    if resultados.multi_face_landmarks:
        for rostros in resultados.multi_face_landmarks:
            dibujo_mesh.draw_landmarks(frame, landmark_list = rostros, 
                                       connections=  mp_cara_mesh.FACEMESH_TESSELATION,
                                       landmark_drawing_spec = aspecto,
                                       connection_drawing_spec = aspecto) 
    cv2.imshow("frame", frame)
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

camara.release()
cv2.destroyAllWindows()