import cv2
import sys
import os

#0: 기본카메라(웹캠) 장치 인덱스
#1: 두번째로 인식된 카메라
#2: 세번째로 인식된 카메라
cap=cv2.VideoCapture(0)

if not cap.isOpened():
    print("장치에 카메라가 없습니다!")
    sys.exit()

#카메라 정보 출력
print("카메라 불러오기 완료")
print(f"카메라 가로사이즈: {int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))}")
print(f"카메라 세로사이즈: {int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))}")
print(f"카메라 프레임수: {int(cap.get(cv2.CAP_PROP_FRAME_COUNT))}")
print(f"카메라 fps: {int(cap.get(cv2.CAP_PROP_FPS))}")

while True:
    ret,frame=cap.read()
    if not ret:
        break

    #-1:모두반전
    #0:상하반전
    #1:좌우반전
    frame=cv2.flip(frame,1)

    cv2.imshow("frame",frame)

    if cv2.waitKey(10)==27:
        break
cap.release()
cv2.destroyAllWindows()