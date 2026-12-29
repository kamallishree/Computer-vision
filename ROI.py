import cv2

image = cv2.imread("sample.jpg")

if image is None:
    print("Image not found")
else:
    roi = image[50:200, 50:200]

    image[220:370, 220:370] = roi

    cv2.imshow("ROI Image", image)

    cv2.imwrite("roi_output.jpg", image)

    cv2.waitKey(0)
    cv2.destroyAllWindows()
