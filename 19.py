import cv2

img = cv2.imread("landing.jpg")

rows = 8
cols = 8

h,w,_ = img.shape

cell_w = w // cols
cell_h = h // rows

for i in range(1,cols):
    cv2.line(img,(i*cell_w,0),(i*cell_w,h),(0,255,0),1)

for j in range(1,rows):
    cv2.line(img,(0,j*cell_h),(w,j*cell_h),(0,255,0),1)

def click(event,x,y,flags,param):
    if event == cv2.EVENT_LBUTTONDOWN:

        col = x // cell_w
        row = y // cell_h

        print("Cell:", row, col)

        cv2.rectangle(
            img,
            (col*cell_w,row*cell_h),
            ((col+1)*cell_w,(row+1)*cell_h),
            (255,0,0),
            3
        )

        cv2.imshow("Grid",img)

cv2.imshow("Grid",img)
cv2.setMouseCallback("Grid",click)

cv2.waitKey(0)
cv2.destroyAllWindows()