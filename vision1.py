# pip install numpy
# pip install opencv-contrib-python -> cv2
# pip install mediapipe -> mp

import cv2

#Iniciamos un capturador de videos (frame)
capturador = cv2.VideoCapture(0) #Webcam #0

# Loop - Ciclo de captura / Ciclo logico / Ciclo de render
# render -> pintado / refrescado
while True:

   ok, frame = capturador.read()

   if ok: 
       cv2.imshow("ventana1", frame)  
   else:
       print("No se pudo capturar el video")

   teclaEscape = cv2.waitKey(1) & 0xFF == 27 #ASCII
   teclaEnter = cv2.waitKey(1) & 0xFF == 13 #ASCII
   teclaA = cv2.waitKey(1) & 0xFF == ord('a') #ASCII
   if teclaEscape:
       print("Escape presionado")
       break
   elif teclaEnter:
       print("Enter presionado")
       break
   elif teclaA:
       print("A presionado")
       break

input("Presiona enter para salir")     

#Liberamos el capturador (destruimos los recursos asociados)
capturador.release()


#Libera las ventanas abiertas
cv2.destroyAllWindows()