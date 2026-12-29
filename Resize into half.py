import cv2

image = cv2.imread("sample.jpg")

if image is None:
    print("Image not found")
else:
    height, width = image.shape[:2]

    half = cv2.resize(image, (width // 2, height // 2))

    double = cv2.resize(image, (width * 2, height * 2))

    cv2.imshow("Original Image", image)
    cv2.imshow("Half Size", half)
    cv2.imshow("Double Size", double)

    cv2.imwrite("half_size.jpg", half)
    cv2.imwrite("double_size.jpg", double)

    cv2.waitKey(0)
    cv2.destroyAllWindows()
