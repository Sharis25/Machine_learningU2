import cv2
import easygui as vent
import numpy as np

imagen = vent.fileopenbox(msg="Abrir Imagen", title="Abrir",  
                           default="", filetypes=["*.jpg"])
img = cv2.imread(imagen)
copia = img.copy()

copia = cv2.cvtColor(copia, cv2.COLOR_BGR2GRAY) 
copia = cv2.GaussianBlur(copia, (9,9),0)
_, valor = cv2.threshold(copia, 250, 255, cv2.THRESH_BINARY)

kernel = np.ones((9,9),np.uint8) 
figura = cv2.morphologyEx(valor, cv2.MORPH_CLOSE, kernel)
bordes = cv2.Canny(figura,3,3)

contornos, _ = cv2.findContours(bordes,
                                cv2.RETR_EXTERNAL,
                                cv2.CHAIN_APPROX_SIMPLE) 

lista = []
for i in range(len(contornos)):
    area = cv2.contourArea(contornos[i])
    if area > 13000:
        print(area)
        cv2.drawContours(img, contornos[i],
                         -1,(0,255,2),5)  
        lista.append(area)
print(f"Los objetos son{len(lista)}")
        
cv2.namedWindow("Canny",cv2.WINDOW_NORMAL) 
cv2.imshow("Canny", bordes)
cv2.namedWindow("VentanaGris",cv2.WINDOW_NORMAL) 
cv2.imshow("VentanaGris", copia)
cv2.namedWindow("Ventana",cv2.WINDOW_NORMAL) 
cv2.imshow("Ventana", img)
cv2.waitKey()
cv2.destroyAllWindows()
