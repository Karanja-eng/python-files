import cv2
import numpy as np
#Load the drawing
image = cv2.imread('test1.jpg', cv2.IMREAD_GRAYSCALE)

#edge detection
edges = cv2.Canny(image, threshold1=50, threshold2=150)

#Line detection
lines = cv2.MoughLinesP(edges, 1, np.pi/180, threshhold= 100,
                        minLineLength = 50, maxLineGap=10)

#Draw the lines on the image
output = cv2.cvtColor(image, cv2.COLOR_GRAY2BGR)
for line in lines:
    x1, y1, x2, y2 = line[0]
    cv2.line(output, (x1, y1,), (x2, y2), (0, 255, 0), 2)

#Save and show the result
cv2.imwrite('detected_lines.jpg')
cv2.imshow('Detected lines', output)
cv2.waitKey(0)
cv2.destroyAllWindows()

'''Train a GAN to replicate and enhance structural drawing
The generator creates new drawings.
the discriminator ensures the output matches the original style'''
#Basic GAN
import tensorflow as tf
from keras.layers import Dense, Flatten, Reshape, Convolution2DTranspose
from keras.models import Sequential

#Generator
def build_generator():
    model = Sequential([
        Dense(256, activation='relu', input_dim = 100),
        Dense(512, activation='relu'),
        Dense(1024, activation='relu'),
        Dense(128 * 128, activation='sigmoid'),
        Reshape((128, 128))])
    return model
#Discriminator
def build_discriminator():
    model = Sequential([
        Flatten(input_shape=(128, 128)),
        Dense(1024, activation='relu'),
        Dense(512, activation='relu'),
        Dense(256, activation='relu'),
        Dense(1, activation='sigmoid')])
    return model
#Compile GAN

