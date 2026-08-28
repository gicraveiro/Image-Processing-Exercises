# Giovana Meloni Craveiro
# 9791264
# SCC0251_Turma01_1Sem_2020 - Image Processing 
# Short Assignment 2 - Image Restoration (attendance)
#
#This code should perform Denoising followed by deblurring

import numpy as np 
import imageio
from numpy.fft import fftn, ifftn, fftshift

def Gaussian_Filter(k,sigma):
	arx = np.arange((-k // 2) + 1.0, (k // 2) + 1.0)
	x,y = np.meshgrid(arx,arx)
	filt = np.exp( -(1/2)*(np.square(x) + np.square(y))/np.square(sigma) )

	return filt/np.sum(filt)

def normalization(img, min_new, max_new):
    abs_img = np.abs(img)
    width, height = img.shape
    normalised = np.zeros((width, height))

    max_curr = np.max(np.abs(img))
    min_curr = np.min(np.abs(img))

    for i in range(width):
    	for j in range(height):
    		pixel = abs_img[i,j]
    		normalised[i,j] = \
    		        (pixel-min_curr)*((max_new-min_new)/(max_curr-min_curr)) + min_new

    return normalised


imagename = str(input()).rstrip()

image = imageio.imread(imagename)

k = int(input()) # filter size, should be a positive and odd integer

sigma = float(input()) # standard deviation, should be 0 < sigma <= 1

gamma = float(input()) # regularization factor, should be 0 <= gamma <= 1

orig_max = np.max(image)
orig_min = np.min(image)

# DENOISING

# Transformation of the image g
G = fftn(image).real

# The filter to the Fourier domain

H = Gaussian_Filter(k, sigma).real
pad = (G.shape[0]//2) - H.shape[0]//2
H = np.pad(H, (pad,pad-1),"constant", constant_values=(0))

# Multiply the transforms
result_img = np.multiply(fftn(image),fftn(H))
result_img = np.real(fftshift(ifftn(result_img))) 

# Normalise the image

result_img = normalization(result_img, 0, orig_max)

img_max = np.max(result_img)
img_min = np.min(result_img)

# RESTORE THE BLUR
# Constrained Least Squares method 
# e² = E {(f-f^)²}

# Fourier transform of a Laplacian operator
p = np.array([[0,-1,0],[-1,4,-1],[0,-1,0]])
pad = (H.shape[0]//2) - p.shape[0]//2
p = np.pad(p, (pad,pad-1),"constant", constant_values=0)
P = fftn(p).real
G = fftn(result_img).real
H = fftn(H).real

#result_img =  np.divide(np.conj(H), (np.real(H)**2 + gamma*(np.real(P)**2)) ).real
result_img = ( np.conjugate(H) / ( np.square( np.abs(H)) + gamma*np.square(np.abs(P))))
result_img = np.multiply(result_img, G)
result_img = np.real(fftshift(ifftn(result_img).real))

# Normalise the image again

result_img = normalization(result_img,0,img_max).real

# Print output - standard deviation value of the image pixels after restoration

print('%.1f' % np.round(np.std(result_img[:]),1))