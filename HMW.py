import cv2
import numpy
import matplotlib.pyplot as plt

def apply_color_filter(image, filter_type):

    filtered_image = image.copy()
    if filter_type == "red_tint":
        filtered_image[:, :, 1] = 0
        filtered_image[:, :, 0] = 0
    elif filter_type == "blue_tint":
        filtered_image[:, :, 1] = 0
        filtered_image[:, :, 2] = 0
    elif filter_type == "green_tint":
        filtered_image[:, :, 0] = 0
        filtered_image[:, :, 2] = 0
    elif filter_type == "increase_red":
        filtered_image[:, :, 2] = cv2.add(filtered_image[:, :, 2], 50)
    elif filter_type == "decrease_blue":
        filtered_image[:, :, 0] = cv2.subtract(filtered_image[:, :, 0], 50)
    elif filter_type == "increase_green":
        filtered_image[:, :, 1] = cv2.add(filtered_image[:, :, 1], 50)
    elif filter_type == "decrease_red":
        filtered_image[:, :, 2] = cv2.subtract(filtered_image[:, :, 2], 50)

    return filtered_image


image_path = "Coding Image.jpg"
image = cv2.imread(image_path)

scale_down = 0.1
image = cv2.resize(image, None, fx=scale_down, fy=scale_down, interpolation=cv2.INTER_LINEAR)

if image is None:
    print("Error: Image not found!")
else:
    filter_type = "original"

    print("Press the following keys to apply filters:")
    print("r - Red Tint")
    print("b - Blue Tint")
    print("g - Green Tint")
    print("i - Increase Red Intensity")
    print("d - Decrease Blue Intensity")
    print("t - Increase Green Intensity")
    print("f - decrease Red Intensity")
    print("o - None")
    print("s - Save Image")
    print("q - Quit")


    while True:
        filtered_image = apply_color_filter(image, filter_type)
        cv2.imshow("Filtered Image", filtered_image)
        key = cv2.waitKey(0) & 0xFF
        
        if key == ord("r"):
            filter_type = "red_tint"
        elif key == ord("b"):
            filter_type = "blue_tint"
        elif key == ord("g"):
            filter_type = "green_tint"
        elif key == ord("i"):
            filter_type = "increase_red"
        elif key == ord("d"):
            filter_type = "decrease_blue"
        elif key == ord("t"):
            filter_type = "increase_green"
        elif key == ord("f"):
            filter_type = "decrease_red"
        elif key == ord("o"):
            filter_type = "original"
        elif key == ord("s"):
            name = input("What wwould you like to name the image?: ")
            cv2.imwrite(name.replace(" ","") + ".jpg", filtered_image)
        elif key == ord("q"):
            print("Exiting...")
            break
        else:
            print("Invalid key! Please use `r`, `b`, `g`, `i`, `d`, `t`, `f`, `n` or `q`.")

cv2.destroyAllWindows()