import cv2

detector=cv2.CascadeClassifier(
    cv2.data.haarcascades+"haarcascade_eye.xml"
)
camera=cv2.VideoCapture(0)
while True:
    hat,frame=camera.read()
    grey=cv2.cvtColor(frame,cv2.COLOR_RGB2GRAY)
    faces=detector.detectMultiScale(grey,1.3,5)
    for (x,y,h,w) in faces:
        cv2.rectangle(frame,(x,y),(x+w,y+h),(255,0,0),2)
        cv2.putText(frame,"humano detectado", (x,y-10),cv2.FONT_HERSHEY_COMPLEX_SMALL,0.7,(255,0,0),2)
    cv2.imshow("detector de faces", frame)
    if cv2.waitKey(1)==27:
        break
camera.release()
cv2.destroyAllWindows()