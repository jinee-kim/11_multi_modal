import cv2
import matplotlib.pyplot as plt

img_gray=cv2.imread("./images/moon_m.jpg",cv2.IMREAD_GRAYSCALE)
img_color_bgr=cv2.imread("./images/moon_m.jpg",cv2.IMREAD_COLOR)
img_color_rgb=cv2.cvtColor(img_color_bgr,cv2.COLOR_BGR2RGB)

plt.subplot(121)
plt.axis("off")
plt.imshow(img_gray,cmap="gray")

plt.subplot(122)
plt.axis("off")
plt.imshow(img_color_rgb)
plt.show()
