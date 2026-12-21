import cv2

img_gray=cv2.imread("./images/cat_m.jpg",cv2.IMREAD_GRAYSCALE)
print("img_gray type: ",type(img_gray))
print("img_gray shape: ",img_gray.shape) #(가로, 세로, 채널)
print("img_gray dtype: ",img_gray.dtype)

img_color=cv2.imread("./images/cat_m.jpg",cv2.IMREAD_COLOR) #기본값은 BGR
print("img_color type: ",type(img_color))
print("img_color shape: ",img_color.shape)
print("img_color dtype: ",img_color.dtype)

#컬러와 그레이스케일 구분
if len(img_color.shape)==3:
    print("img_color: 컬러이미지")
else:
    print("흑백 이미지")

#너비, 높이
h,w=img_color.shape[:2]
print("이미지의 높이 px: ",w)
print("이미지의 너비 px: ",h)

#특정 값으로 색 정보를 마스킹
img_color[:,:]=(255,50,120)
cv2.imshow("img_color",img_color)
cv2.waitKey(0)