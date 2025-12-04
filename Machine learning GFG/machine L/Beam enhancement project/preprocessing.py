import cv2



def load_image(image_path,grayscale = True):
    if grayscale:
        return cv2.imread(image_path, cv2.IMREAD_GRAYSCALE)
    return cv2.imread(image_path)

def preprocess_image(image):
    return cv2.GaussianBlur(image, (5,5), 0)