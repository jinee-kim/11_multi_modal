import cv2
import numpy as np
import matplotlib.pyplot as plt

#srcQuad = [[199, 144], [385, 179], [322, 350], [120, 309]]

img = cv2.imread("./images/moon_m.jpg")

#medianBlur
dst1=cv2.medianBlur(img,5)

cv2.imshow("img",img)
cv2.imshow("dst1",dst1)

cv2.waitKey(0)
cv2.destroyAllWindows()