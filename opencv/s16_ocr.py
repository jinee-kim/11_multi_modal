import cv2
import pytesseract

img=cv2.imread("./images/hello_world.jpg")
gray=cv2.cvtColor(img,cv2.COLOR_BGR2GRAY)

#전처리(1차시도, 번짐이 너무 심해서 실패)
#_,binary=cv2.threshold(gray,0,255,cv2.THRESH_BINARY+cv2.THRESH_OTSU)
#text=pytesseract.image_to_string(binary,lang="kor+eng")
#print(text)
#cv2.imshow("binary",binary)

#전처리(2차시도, 임계점을 제대로 찾지 못해 실패)
#gray=cv2.resize(gray,None,fx=3,fy=3,interpolation=cv2.INTER_CUBIC)
#gray=cv2.medianBlur(gray,5)
#_,binary=cv2.threshold(gray,0,255,cv2.THRESH_BINARY)
#cv2.imshow("binary",binary)

#전처리(3차시도, 초록색기준으로 매우 밝은 값 기준으로 임계점 찾기. 성공!)
green=img[:,:,1]
#_,binary=cv2.threshold(green,190,255,cv2.THRESH_BINARY_INV)
#cv2.imshow("binary",binary)
#text=pytesseract.image_to_string(binary,lang="kor+eng")
#print(text)

t1, _ = cv2.threshold(green, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)
# 2단계: 밝은 픽셀만 모아 번진 빛과 글자 분리
bright = green[green > t1].reshape(-1, 1)
t2, _ = cv2.threshold(bright, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)
# 흰 배경에 검은 글자로 변환
_, binary = cv2.threshold(green, t2, 255, cv2.THRESH_BINARY_INV)
cv2.imshow("binary",binary)

cv2.waitKey(0)
cv2.destroyAllWindows()