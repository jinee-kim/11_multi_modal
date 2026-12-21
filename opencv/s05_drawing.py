import cv2
import numpy as np

#1. line: 직선
#cv2.line(이미지,(to),(from),(BGR),굵기(weight))
img=np.full((500,500,3),255,np.uint8)
cv2.line(img,(10,10),(100,100),(255,0,0),5)
cv2.line(img,(490,10),(400,100),(255,0,0),5)

cv2.line(img,(0,200),(100,350),(255,0,0),5)
cv2.line(img,(100,350),(250,400),(255,0,0),5)
cv2.line(img,(250,400),(400,350),(255,0,0),5)
cv2.line(img,(400,350),(500,200),(255,0,0),5)

#2. rectangle: 사각형
#cv2.rectangle(이미지,(x,y,width,height),(BGR),thickness(채우기 유무),굵기)
#cv2.rectangle(img,(100,100,200,200),(255,0,0),1)
#cv2.rectangle(img,(100,100,200,200),(255,0,0),-1)
cv2.rectangle(img,(100,100,200,200),(255,0,0))

#3. circle: 원형
#cv2.circle(이미지,(중심좌표),반지름,(BGR),굵기)
cv2.circle(img,(250,250),50,(0,0,255),2)

#4. putText:텍스트 삽입
#cv2.putText(이미지,"문자열",(시작좌표),폰트페이스,폰트크기(ENUM),thickness,라인타임)
cv2.putText(img,"TextTest",(100,200),cv2.FONT_HERSHEY_DUPLEX,1,cv2.LINE_4)

cv2.imshow("img",img)
cv2.waitKey(0)