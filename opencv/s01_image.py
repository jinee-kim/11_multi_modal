import cv2

#print("현재 opencv 버전", cv2.__version__)

#imread: 이미지를 cv2에서 읽어오는 함수
img1 = cv2.imread("./images/cat.jpg")

#imshow: 불러온 이미지를 출력하는 함수
cv2.imshow("cat", img1)

#흑백
img2=cv2.imread("./images/cat.jpg",cv2.IMREAD_GRAYSCALE)
cv2.imshow("graycat",img2)

# waitKey: 이미지창을 고정시키는 함수
cv2.waitKey()
cv2.destroyAllWindows()