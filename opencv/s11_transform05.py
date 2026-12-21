import cv2
import numpy as np

#점 1: (199, 144)
#점 2: (385, 179)
#점 3: (322, 350)
#점 4: (120, 309)
#srcQuad = [[199, 144], [385, 179], [322, 350], [120, 309]]

img=cv2.imread("./images/card_m.jpg")

w,h=400,560
srcQuad=np.array([[199, 144], [385, 179], [322, 350], [120, 309]],dtype=np.float32)

dstQuad=np.array([[0,0],[w,0],[w,h],[0,h]],dtype=np.float32)

pers=cv2.getPerspectiveTransform(srcQuad,dstQuad)
dst=cv2.warpPerspective(img,pers,(w,h))
cv2.imshow("img",img)
cv2.imshow("dst",dst)
cv2.waitKey(0)
cv2.destroyAllWindows()