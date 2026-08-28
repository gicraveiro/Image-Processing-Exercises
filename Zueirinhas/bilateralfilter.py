#
# Bilateral Filter
# Author: Giovana Craveiro


import numpy as np
import imageio

def Bilateral_Filter_1(img,n,sigmaS,sigmaR): # Method 1 - Bilateral Filter
    
    gr_f = np.zeros((n,n),dtype=np.float) # creates matrix to store range Gaussian
    gs_f = np.zeros((n,n),dtype=np.float) # creates matrix to store spatial Gaussian component

    a = int((n-1)/2) # (a,a) is the value of the center of the filter, a can be used to adequately walk through the neighborhood of each pixel, with its center placed at the origin, according to n given

    # CREATING FILTER

    #Gaussian Spatial Component
    for x in range(-a,a+1): # values of x and y of each position of an n-sized matrix are needed to calculate euclidean distance from each position to the center
        for y in range(-a,a+1):
            euc = np.sqrt((np.square(x) + np.square(y))) #applies the euclidean distance between the position and the center to find the x value to use in Gaussian kernel equation
            gs_i = float(1) / (2*np.pi*np.square(sigmaS)) #applies the Gaussian kernel equation G(euc,sigmaS) for each pixel of the gaussian spatial component
            gs_i = gs_i * (np.exp( float(-np.square(euc)) / float(( 2*np.square(sigmaS)) ) ) )
            gs_f[x,y] = float(gs_i)

    height, width = img.shape # gets height and width of the original image
    subimg = np.zeros((n,n),dtype=np.float) #creates submatrix to store the current neighborhood of the point being calculated
    result_img = np.zeros(img.shape,dtype=np.uint8) #creates a new empty image with size nxn to store the final image

    #Convolution
    for i in range (a,height-a): # walks through the final image
        for j in range(a,width-a):

            I_f = float(0) # value for the pixel to be calculated is initiated at 0
            W_p = float(0) # normalization factor for the pixel is initiated at 0

            subimg = img[(i-a):(i+a+1), (j-a):(j+a+1)] #gets current submatrix of pixel neighborhood in order to apply filter on it

            for x in range(n): # walks through neighborhood matrix of the current point
                for y in range(n):
                    #Range Gaussian Component
                    dif = float(subimg[x,y]) - float(subimg[a,a])# calculates distance between the current position and the center of the neighborhood matrix, in order to find the x value to use in Gaussian kernel equation
                    gr_i = 1 / (2*np.pi*np.square(sigmaR)) # applies the Gaussian Kernel equation G(dif,sigmaR) for each pixel of the range gaussian component
                    gr_i = gr_i * (np.exp( -np.square(dif) / ( 2*np.square(sigmaR) ) ) )
                    gr_f[x,y] = float(gr_i)

                    w_i = float(gs_f[x,y])*float(gr_f[x,y]) # calculates the value of the filter for each pixel in the neighborhood by multiplying tha range Gaussian and the spatial Gaussian components

                    W_p = W_p + float(w_i) # calculates normalization factor 

                    I_f = I_f + float(w_i*subimg[x,y]) # applies the filter to each point of the neighborhood, by multiplying the filter local value and the neighborhood pixel and summing them all
     
            result_img[i,j] = int(I_f/W_p) # fills up position [x,y] of the final image with the correct number    
    b = int(a/2)
    result_img = np.delete(result_img,np.s_[0:a],0) #removes image padding from original image
    result_img = np.delete(result_img,np.s_[0:a],1)
    result_img = np.delete(result_img,np.s_[height-b-a-1:height-a],0)
    result_img = np.delete(result_img,np.s_[width-b-a-1:width-a],1)

    return result_img



imagename = str(input()).rstrip() # reads the name of the reference image file

image = imageio.imread(imagename) # reads the image

height, width = image.shape # gets size of both dimensions of the image

n = int(input()) #size of the filter n 

sigmaS = float(input()) 

sigmaR = float(input())

a = int((n-1)/2) # calculates size of the padding required
image = np.pad(image,(a,a),mode='constant',constant_values=(0)) #adds image padding

result_img = Bilateral_Filter_1(image,n,sigmaS,sigmaR)

b = int(a/2)

image = np.delete(image,np.s_[0:a],0) #removes image padding from original image
image = np.delete(image,np.s_[0:a],1)
image = np.delete(image,np.s_[height-b:height+1],0)
image = np.delete(image,np.s_[width-b:width+1],1)

result_img = result_img.astype(np.uint8)
