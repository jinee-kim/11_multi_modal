import cv2
import sys
import os

cap=cv2.VideoCapture(0)

if not cap.isOpened():
    print("장치에 카메라가 없습니다!")
    sys.exit()

w=int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
h=int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
frame_cnt=cap.get(cv2.CAP_PROP_FRAME_COUNT)
fps=cap.get(cv2.CAP_PROP_FPS)

fourcc=cv2.VideoWriter_fourcc(*"DIVX")
out_path="./videos/out/camera_out.avi"

os.makedirs(os.path.dirname(out_path),exist_ok=True)
out=cv2.VideoWriter(out_path,fourcc,fps,(w,h))

while True:
    ret,frame=cap.read()
    if not ret:
        break

    out.write(frame)
    cv2.imshow("frame",frame)

    if cv2.waitKey(10)==27:
        break

cap.release()
out.release()   
cv2.destroyAllWindows()
print("카메라 저장완료")