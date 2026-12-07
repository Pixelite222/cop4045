"""
This example demonstrates how to use NumPy to do image transition.
"""

import numpy as np
import matplotlib
import matplotlib.pyplot as plt
import matplotlib.animation as animation
import sys

def image_load(filename):
    return plt.imread(filename)

#part a
def convert_bw(img):
    '''
    Converts a colored image to greyscale
    Acheives this by averaging the color values of the pixels, reshaping the averaged array to fit the desired dimension, and then multiplying aganst a matrix with 3 ones repeated per row, giving the same value 3 times
    Takes ndarray with shape (h, w, 3) and dtype np.uint8
    returns grayscale version of img, with same shape and dtype
    '''
    grey = np.mean(img, -1)
    grey = grey.reshape(img.shape[0], img.shape[1], 1)
    
    ones = np.ones([img.shape[0], img.shape[1], 3], img.dtype)

    grey_fin = grey * ones

    grey_fin = np.uint8(grey_fin)

    return grey_fin


def image_gen(file1, steps=30): #Removed file 2 since we are now converting 1 image
    """Generator for image arrays."""
    img1 = image_load(file1) # load image file into ndarray
    #Make image 2 the black and white image 
    img2 = convert_bw(img1) #Original image_load(file2)

    #Unneeded now but keeping as it can still identify some error in convert_bw I didn't notice
    if img1.shape != img2.shape:
        print("Error: the two images have different shapes.", file=sys.stderr)
        exit(2)
    
    # go from img1 to img2 than back to img1. s varies from 0 to 1 and then back to 0:

    svalues = np.hstack([np.linspace(0.0, 1.0, steps), np.linspace(1.0, 0, steps)])

    # construct now the list of images, so that we don't have to repeat that later:
    images = [np.uint8(img1 * (1.0 - s) + img2 * s) for s in svalues]

    # get a new image as a combination of img1 and img2
    while True: # repeat all images in a loop
        for img in images:
            yield img

fig = plt.figure()
# create image plot and indicate this is animated. Start with an image.
im = plt.imshow(image_load("florida-keys-800-480.jpg"), interpolation='none', animated=False) #Had to change animated to False as it wouldn't show the images when true

# the two images must have the same shape:
imggen = image_gen("florida-keys-800-480.jpg") #Second Image "Grand_Teton-800-480.jpg", steps=30)

# updatefig is called for each frame, each update interval:
def updatefig(*args):
    global imggen
    img_array = next(imggen) # get next image animation frame
    im.set_array(img_array) # set it. FuncAnimation will display it
    return (im,)

# create animation object that will call function updatefig every 60 ms
ani = animation.FuncAnimation(fig, updatefig, interval=60, blit=False)
plt.title("Image transformation")
plt.show()


