import cv2 
import numpy as np

def detect_edges(image, threshold1 = 50, threshold2 = 150):
    #Detect edges in the image using cany edge detection
    return cv2.Canny(image, threshold1, threshold2)

def detect_lines(image, min_line_length=50, max_line_gap=10):
    '''Detect lines in the image using hough Transform''' 
    edges = detect_edges(image)
    lines = cv2.HoughLinesP(edges, 1, np.pi /180, threshold = 100,
                    minLineLength = min_line_length, maxLineGap = max_line_gap)
    return lines

def draw_lines(image, lines, color=(0, 255, 0), thickness = 2):
    #Draw detected lines on the image
    output = cv2.cvtColor(image, cv2.COLOR_BAYER_BG2BGR)
    if lines is not None:
        for line in lines:
            x1, y1, x2, y2 = line[0]
            cv2.line(output, (x1, y1), (x2, y2), color, thickness)
    return output
