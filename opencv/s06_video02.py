import cv2
import sys
import os

cap=cv2.VideoCapture("./videos/cat.mp4")
frame_idx=0

while True:
    ret,frame=cap.read()
    if not ret:
        break

    frame_idx+=1

    #고정 텍스트 출력
    cv2.putText(frame,"cat",(100,200),cv2.FONT_HERSHEY_DUPLEX,1,(255,255,255),cv2.LINE_4)
    info_text=f"Frame: {frame_idx}"
    cv2.putText(frame,info_text,(0,50),cv2.FONT_HERSHEY_DUPLEX,1,(255,255,255),cv2.LINE_4)

    cv2.imshow("frame",frame)
    if cv2.waitKey(10)==27:
        break
cap.release()
cv2.destroyAllWindows()