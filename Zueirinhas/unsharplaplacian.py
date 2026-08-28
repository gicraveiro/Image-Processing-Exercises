#
# Unshrp Mask using the Laplacian Filter
# Author: Giovana Craveiro

import numpy as np
import imageio

def Laplacian_Filter_2(img,c,kernel): # Method 2 - Unsharp Mask using the Laplacian Filter

    if kernel == 1:
        k = np.matrix([[0,-1,0],[-1,4,-1],[0,-1,0]]) # creates kernel 1
    elif kernel == 2:
        k = np.matrix([[-1,-1,-1],[-1,8,-1],[-1,-1,-1]]) #creates kernel 2

    height, width = img.shape
    neighborhood = np.zeros((3,3),dtype=np.float) # creates submatrix to store the current neighborhood of the point being calculated
    result_img = np.zeros(img.shape,dtype=np.float) # creates a new empty matrix with the same size as the original image to store the final image
    neigh_pix = 0

    #Convolution with chosen kernel
    for i in range(1,height-1): # walks through the whole image
        for j in range(1,width-1):

            neighborhood = img[(i-1):(i+2),(j-1):(j+2)] # defines the current neighborhood centered in the point i[i,j]
            neighborhood = neighborhood
            img_pixel = 0
            
            for x in range(3): # walks through the current neighborhood calculating the convolution
                for y in range(3):
                    neigh_pix = k[x,y] * neighborhood[x,y]
                    img_pixel = img_pixel  + neigh_pix 
                    
            result_img[i,j] = img_pixel 
    
    result_img = np.delete(result_img,0,0)
    result_img = np.delete(result_img,0,1)  
    result_img = np.delete(result_img,height-2,0)
    result_img = np.delete(result_img,width-2,1) #removes padding of the final image

    img = np.delete(img,0,0)
    img = np.delete(img,0,1)  
    img = np.delete(img,height-2,0)
    img = np.delete(img,width-2,1) #removes padding of the original image temporarily to adequately make operations

    img_min = np.min(result_img) # gets minimum and maximum value of the altered image
    img_max = np.max(result_img)

    result_img = (result_img - img_min)*255/ (img_max - img_min)# scales the final image using normalization (0-255)
    result_img = (c*result_img) + img # adds the filtered image, multiplied by c, back to the original image

    img_min = np.min(result_img) # gets minimum and maximum value of the altered image
    img_max = np.max(result_img)

    result_img = (result_img - img_min)*255/ (img_max - img_min)# scales the final image using normalization (0-255)

    return result_img

imagename = str(input()).rstrip() # reads the name of the reference image file

image = imageio.imread(imagename) # reads the image

height, width = image.shape # gets size of both dimensions of the image

c = float(input())

kernel = int(input())

image = np.pad(image,(1,1),mode='constant',constant_values=(0)) #adds image padding
    
result_img = Laplacian_Filter_2(image,c,kernel) #gets image with filter applied

image = np.delete(image,0,0) #removes image padding from original image
image = np.delete(image,0,1)
image = np.delete(image,height-2,0)
image = np.delete(image,width-2,1)

result_img = result_img.astype(np.uint8)
