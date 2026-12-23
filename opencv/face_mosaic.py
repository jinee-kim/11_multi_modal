#[문항 1] 수동 얼굴 블러 코드 구현 (40점)
#임의의 이미지 1장(person.jpg)을 불러와 지정한 얼굴 좌표 영역만 블러 처리하고 blurred_face.jpg로 저장하는 OpenCV 코드를 작성하시오.
#필수 포함: 이미지 로드 실패 예외 처리, 좌표 경계 클리핑, 커널 크기(ksize) 파라미터화.

import cv2
import numpy as np
import matplotlib.pyplot as plt

pts = []

def on_mouse(event, x, y, flags, param):
    if event == cv2.EVENT_LBUTTONDOWN and len(pts) < 4:
        pts.append([x, y])
        print(f"점 {len(pts)}: ({x}, {y})")

        cv2.circle(param, (x, y), 6, (0, 0, 255), -1)
        cv2.imshow("pick", param)

        if len(pts) == 4:
            print("\nsrcQuad =", pts)

img = cv2.imread("./images/person.jpg")
if img is None:
    raise FileNotFoundError("이미지를 불러올수 없습니다")
canvas = img.copy()

cv2.imshow("pick", canvas)
cv2.setMouseCallback("pick", on_mouse, canvas)
cv2.waitKey(0)
cv2.destroyAllWindows()

#블러를 처리할 영역
srcQuad =np.array(pts,np.int32)

#전체 이미지에 가우시안 블러
blurred=cv2.GaussianBlur(img,(31,31),15)

#마스크를 넣을 영역만 흰색으로 칠하는 마스크 생성
mask=np.zeros(img.shape[:2],dtype=np.uint8)
cv2.fillPoly(mask,[srcQuad],255)

result=np.where(mask[:,:,None]==255,blurred,img)

img_rgb=cv2.cvtColor(img,cv2.COLOR_BGR2RGB)
result_rgb=cv2.cvtColor(result,cv2.COLOR_BGR2RGB)

#이미지 저장
if cv2.imwrite("./images/blurred_face.jpg",result):
    print("이미지 저장완료")
else:
    print("이미지 저장실패")

plt.figure(figsize=(10,4))
plt.subplot(1,2,1)
plt.imshow(img_rgb)
plt.title("Original")
plt.axis("off")

plt.subplot(1,2,2)
plt.imshow(result_rgb)
plt.title("blurred")
plt.axis("off")

plt.show()

#[문항 2] 블러 방식 및 커널 크기 영향 (25점)
#cv2.GaussianBlur의 커널 크기(ksize, 홀수)와 sigmaX를 키웠을 때 비식별화 강도와 연산 비용이 어떻게 달라지는지 설명하시오
#커널 사이즈가 커지면 블러를 계산할때 한 픽셀당 참고하는 주변 픽셀의 갯수가 늘어나므로 연산 비용이 올라간다. 또한 주변 픽셀의 영향이 커지므로 비식별화 강도 또한 올라간다.
#sigmaX의 값이 커질수록 중심픽셀보다 블러를 계산할 때 참고하는 주변픽셀에 가중치가 더 많이 부여되므로 비식별화의 강도가 올라간다.

#[문항 3] 좌표 기반 처리의 한계 및 보완 (20점)
#자동 탐지 없이 고정 좌표로 얼굴을 블러 처리할 때 발생하는 문제(인물 위치 변경, 해상도 리사이즈 시 좌표 어긋남,
#다중 인물 누락)를 2가지 이상 적고 해결 방안을 제시하시오.
#매번 인력으로 직접 좌표를 입력하기때문에 작은 객체를 놓치거나, 휴먼 에러로 처음부터 블러의 좌표가 어긋나거나, 다른 이미지가 들어올 시 다시 처음부터 수동으로 블러 처리를 해야 한다는 문제들이 있다.
#객체탐지 모델과 병행하여 자동으로 원하는 객체의 좌표를 추출해 블러 처리를 하는 로직을 수행하면 대부분의 상황에 자동으로 대응하는것이 가능하다.
