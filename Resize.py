import cv2
import matplotlib.pyplot as plt

image = cv2.imread("sample.jpg")

if image is None:
    print("Image not found")
else:
    nearest = cv2.resize(image, (300, 300),
                         interpolation=cv2.INTER_NEAREST)

    bilinear = cv2.resize(image, (300, 300),
                          interpolation=cv2.INTER_LINEAR)

    bicubic = cv2.resize(image, (300, 300),
                         interpolation=cv2.INTER_CUBIC)

    plt.figure(figsize=(10, 4))

    plt.subplot(1, 3, 1)
    plt.imshow(cv2.cvtColor(nearest, cv2.COLOR_BGR2RGB))
    plt.title("Nearest Neighbour")
    plt.axis("off")

    plt.subplot(1, 3, 2)
    plt.imshow(cv2.cvtColor(bilinear, cv2.COLOR_BGR2RGB))
    plt.title("Bilinear")
    plt.axis("off")

    plt.subplot(1, 3, 3)
    plt.imshow(cv2.cvtColor(bicubic, cv2.COLOR_BGR2RGB))
    plt.title("Bicubic")
    plt.axis("off")

    plt.show()
