# Giovana Meloni Craveiro
# 9791264
# SCC0251_Turma01_1Sem_2020 - Image Processing 
# Assignment 3 - Mathematical Morphology for Color Image Processing
#
#

import numpy as np
import imageio
import cv2
from scipy import ndimage
from skimage.morphology import disk
import sklearn
from sklearn.metrics import mean_squared_error
import matplotlib

def normalization(img,new_min,new_max):

    old_max = np.max(img) # np.abs(img) ?
    old_min = np.min(img)
    img_normalized = ((img - old_min) * ((new_max - new_min)/(old_max - old_min))) + new_min

    return img_normalized

def opening(img, k, disk):

    #print (img)
    img_opened = img
    img_opened[:,:,0] = cv2.morphologyEx(img_opened[:,:,0],cv2.MORPH_OPEN, disk)
    img_opened[:,:,1] = cv2.morphologyEx(img_opened[:,:,1],cv2.MORPH_OPEN, disk)
    img_opened[:,:,2] = cv2.morphologyEx(img_opened[:,:,2],cv2.MORPH_OPEN, disk)

    #print("skip")
    #print(img_opened)
    #print("now img again")
    #print(img)
    return img_opened
	#R = img[:,:,0]
    #G = img[:,:,1]
    #B = img[:,:,2]

filename = str(input()).rstrip()

img = imageio.imread(filename)

k = int(input())
option = int(input())

disk = disk(k) # disk structuring element

if option == 1:
	
	result_img = opening(img, k, disk)# RGB Opening


if option == 2:

    # Conversion to HSV

    img_hsv = matplotlib.colors.rgb_to_hsv(img)

    # Normalization of the H channel

    img_hsv[:,:,0] = normalization(img_hsv[:,:,0].astype(np.uint32),0,255)

    # Morphological gradient
    
    gradient = cv2.morphologyEx(img_hsv[:,:,0],cv2.MORPH_GRADIENT,disk)

    # Normalization of the Morphological gradient

    gradient_normalized = normalization(gradient,0,255)

    # New RGB image having: normalized gradient in the R channel, opening o the normalized H in G channel, closing of the normalized H in B channel

    matplotlib.colors.hsv_to_rgb(gradient_normalized)

# Computation of the RMSE


img = imageio.imread(filename)
#print('retrieving 1')
#print(img)
#print('comparing with 2')
#print(result_img)

rmse = (np.sqrt( np.sum ( np.square (np.subtract(result_img,img).astype(np.int32)) ).astype(np.int32) ).astype(np.int32) ).astype(np.int32)
#mse = sklearn.metrics.mean_squared_error(result_image, img)
#rmse = np.sqrt(mse)

# Print of the result

print('%.4f' % rmse)