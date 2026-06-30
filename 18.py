import cv2
import numpy as np
cap = cv2.VideoCapture(0)
while True:
    ret, frame = cap.read()
    hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)
    lower_red = np.array([0,120,70])
    upper_red = np.array([10,255,255])
    mask = cv2.inRange(hsv, lower_red, upper_red)
    contours,_ = cv2.findContours(
        mask,
        cv2.RETR_TREE,
        cv2.CHAIN_APPROX_SIMPLE
    )
    if len(contours) > 0:
        c = max(contours,key=cv2.contourArea)
        (x,y),radius = cv2.minEnclosingCircle(c)
        cv2.circle(frame,(int(x),int(y)),int(radius),(0,255,0),2)
        cv2.putText(frame,
                    "Object Detected",
                    (20,40),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    1,(0,255,0),2)
    else:
        cv2.putText(frame,
                    "Object Lost",
                    (20,40),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    1,(0,0,255),2)
    cv2.imshow("Tracking",frame)
    if cv2.waitKey(1) == 27:
        break
cap.release()
cv2.destroyAllWindows()


