#
# Vignette Filter
# Author: Giovana Meloni Craveiro

import numpy as np
import imageio

def Vignette_Filter_3(img,sigmaRow,sigmaCol): # Method 3 - Vignette Filter
   
    height,width = img.shape

    if height%2 == 0:
        a = int((height/2)-1) #defines centered position of the image
    else:
        a = int((height-1)/2)
    if width%2 == 0:
        b = int((width/2)-1)
    else:
        b = int((width-1)/2)

    gs_row = np.zeros((1,height),dtype=np.float) #creates 1D gaussian kernels
    gs_col = np.zeros((1,width),dtype=np.float)
    result_img = np.zeros((height,width),dtype=np.uint8)

    i = int(0)

    #Gaussian kernel with row size
    for x in range(-a,a+1): # values of x and y of each position of an n-sized matrix are needed to calculate euclidean distance from each position to the center
       gs_x = float(1) / (2*np.pi*np.square(sigmaRow)) #applies the Gaussian kernel equation G(euc,sigmaS) for each pixel of the gaussian spatial component
       gs_x = gs_x * (np.exp( float(-np.square(x)) / float(( 2*np.square(sigmaRow)) ) ) )
       gs_row[0][i] = float(gs_x)
       i = i + 1

    i = 0

    #Gaussian kernel with column size
    for x in range(-b,b+1):
        gs_x = float(1) / (2*np.pi*np.square(sigmaCol)) #applies the Gaussian kernel equation G(euc,sigmaS) for each pixel of the gaussian spatial component
        gs_x = gs_x * (np.exp( float(-np.square(x)) / float(( 2*np.square(sigmaCol)) ) ) )
        gs_col[0][i] = float(gs_x) 
        i = i + 1

    result_img = np.matmul(gs_row.T,gs_col) # matrix product of the row vector transposed and the column vector
    result_img = np.multiply(result_img,img) # multiplies element by element the matrix obtained by the original image

    img_min = np.min(result_img) # gets minimum and maximum value of the altered image
    img_max = np.max(result_img)

    result_img = (result_img - img_min)*255/ (img_max - img_min)# scales the final image using normalization (0-255)

    return result_img.astype(np.uint8)    

imagename = str(input()).rstrip() # reads the name of the reference image file

image = imageio.imread(imagename) # reads the image

height, width = image.shape # gets size of both dimensions of the image


sigmaRow = float(input())

sigmaCol = float(input())

result_img = Vignette_Filter_3(image,sigmaRow,sigmaCol)

result_img = result_img.astype(np.uint8)