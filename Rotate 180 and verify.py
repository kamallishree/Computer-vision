import cv2

image = cv2.imread("sample.jpg")

if image is None:
    print("Image not found")
else:
    height, width = image.shape[:2]

    rotated = cv2.rotate(image, cv2.ROTATE_180)

    new_height, new_width = rotated.shape[:2]

    print("Original Dimensions:", width, "x", height)
    print("Rotated Dimensions:", new_width, "x", new_height)

    cv2.imshow("Original Image", image)
    cv2.imshow("180 Degree Clockwise Rotation", rotated)

    cv2.imwrite("rotated180.jpg", rotated)

    cv2.waitKey(0)
    cv2.destroyAllWindows()
