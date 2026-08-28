# Giovana Meloni Craveiro
# 9791264
# SCC0251_Turma01_1Sem_2020 - Image Processing 
# Assignment1 - Intensity Transformations
#

import numpy as np 
import imageio

def function1(img):
#Inversion: T(i) = 255 − i;

    modimg = 255 - img
    
    return modimg
    
def function2(img, c, d):
#2. Constrast modulation: T(i) = (i−a)*( (d-c)/(b-a) ) + c
# This linear transformation modifies the range of the input image [a; b] into a new 
#range [c; d]. That means: a is the lowest image intensity value, b the highest image
# intensity value; c and d are the parameters of the new lowest and highest values, respectively.
    
    a = np.min(img)
    b = np.max(img)
    
    modimg = ((img-a) * ((d-c)/(b-a)) ) + c
    
    return modimg

def function3(img):
#3. Logarithmic Function: T(i) = 255 * ( log2(1 + i) / log2(1 + R) )
# where R is the highest image intensity value;
    
    R = np.max(img)
    aux = 1 + R
    aux = 255/(np.log2(aux)) 
    modimg = (aux * np.log2(1+img.astype(np.int32))).astype(np.uint8)
    
    return modimg

def function4(img, W, y):
#4. Gamma adjustment: T(i) = W i^λ
    
    modimg = W*np.power(img,y)
    
    return modimg

# First step - parameter inputs - all the values needed from the user are asked


filename1 = str(input()).rstrip() #parameter for the image name input

img1 = imageio.imread(filename1) #reads the image

T = int(input()) #value that indicates which transformation function should be used from 1 to 4

S = int(input()) #value that indicates to save the image if equals to 1

# Second step - the function corresponding to the transformation asked is called 

if T == 1:# Inversion
    modimg = function1(img1)
    
elif T == 2: # Constrast modulation,this transformation requires additional parameters c and d
    c = int(input()) # new lowest value
    d = int (input()) # new highest value
    modimg = function2(img1,c,d)
    
elif T == 3:# Logarithmic function
    modimg = function3(img1)
    
elif T == 4:# Gamma adjustment, this transformation requires additional parameters W and y
    W = int(input())  
    y = float(input())
    modimg = function4(img1,W,y)
    
else:
    print("Invalid function value, function number options are 1,2,3 and 4. Please restart")

#Third step - comparing the modified image modimg with the reference image img1, using the following formula
# RSE = sqrt(∑i∑j (m(i,j) - r(i,j))²),  in which m is the modified image and r is the reference image
    
rse = (np.sqrt( np.sum ( np.square (np.subtract(modimg.astype(np.int32),img1.astype(np.int32)) ) ) ) )
    
#Fourth step - printing the comparison with four decimal places
    
print("%.4f" % rse)
    
#Fifth step - saving the image if desired, in which case S would be equal to 1
    
if S == 1:
    imageio.imwrite("modifiedimage.jpg",modimg)





