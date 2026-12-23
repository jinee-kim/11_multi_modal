import cv2
import numpy as np
import matplotlib.pyplot as plt

#srcQuad = [[199, 144], [385, 179], [322, 350], [120, 309]]

img = cv2.imread("./images/person.jpg")

#블러를 처리할 영역
srcQuad =np.array( [[199, 144], [385, 179], [322, 350], [120, 309]],np.int32)

#전체 이미지에 가우시안 블러
blurred=cv2.GaussianBlur(img,(31,31),15)

#마스크를 넣을 영역만 흰색으로 칠하는 마스크 생성
mask=np.zeros(img.shape[:2],dtype=np.uint8)
cv2.fillPoly(mask,[srcQuad],255)

result=np.where(mask[:,:,None]==255,blurred,img)

img_rgb=cv2.cvtColor(img,cv2.COLOR_BGR2RGB)
result_rgb=cv2.cvtColor(result,cv2.COLOR_BGR2RGB)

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