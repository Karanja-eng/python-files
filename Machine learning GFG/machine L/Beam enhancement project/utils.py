import os 
import cv2

def save_image(image, output_path):
    '''Save an Image to the specified path'''
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    cv2.imwrite(output_path, image)

def log_message(message):
        """simple logging utility"""
        print(f"[INFO]: {message}")