import cv2
import pyttsx3 # type: ignore
import numpy as np

voz = pyttsx3.init()
voces = voz.getProperty('voices')
voz.setProperty('rate',130)
voz.setProperty('volume',2)
voz.setProperty('voice',voces[0].id)
voz.say("grabacion iniciada")
voz.runAndWait()
camara = cv2.VideoCapture(0)
salida = cv2.VideoWriter('video.avi',
                         cv2.VideoWriter_fourcc(*'XVID'),
                         20.0,(640,480))
terminado = False

while(camara.isOpened()):
    f,frame = camara.read()
    if f == True:
        frame = cv2.flip(frame,1)
        cv2.imshow("Frame",frame)
        salida.write(frame)
        key = cv2.waitKey(1)
        if key == ord('a'):
            break
    else:
        break

camara.release()
salida.release()
cv2.destroyAllWindows()

if terminado:
    voz.say("Grabacion terminada")
    voz.runAndWait()