import cv2

image = cv2.imread("sample.jpg")

if image is None:
    print("Image not found")
else:
    rotate90 = cv2.rotate(image, cv2.ROTATE_90_CLOCKWISE)
    rotate180 = cv2.rotate(image, cv2.ROTATE_180)
    rotate270 = cv2.rotate(image, cv2.ROTATE_90_COUNTERCLOCKWISE)

    cv2.imshow("Original Image", image)
    cv2.imshow("90 Degree Rotation", rotate90)
    cv2.imshow("180 Degree Rotation", rotate180)
    cv2.imshow("270 Degree Rotation", rotate270)

    cv2.imwrite("rotate90.jpg", rotate90)
    cv2.imwrite("rotate180.jpg", rotate180)
    cv2.imwrite("rotate270.jpg", rotate270)

    cv2.waitKey(0)
    cv2.destroyAllWindows()
